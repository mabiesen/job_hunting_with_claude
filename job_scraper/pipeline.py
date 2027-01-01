"""One job run: JobSpy search -> add ZipRecruiter jobs -> descriptions -> CSV.

Run without Claude (no ZipRecruiter jobs):  python pipeline.py
"""
import json
import logging
import re
import threading
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
from mcp.server.mcpserver.exceptions import ToolError  # its message reaches Claude; others are hidden

import config
import ziprecruiter
from scrape_jobs import search_jobs

log = logging.getLogger(__name__)

_lock = threading.Lock()
_runs: dict[str, dict] = {}  # runs started by this process

PENDING = (ziprecruiter.NOT_FETCHED, ziprecruiter.BLOCKED)  # descriptions that can still be fetched


def ziprecruiter_rows(jobs: list[dict]) -> pd.DataFrame:
    """Convert jobs in the ZipRecruiter connector's format to our columns."""
    rows = []
    for job in jobs:
        salary = job.get("salary") or {}
        low, high = salary.get("min_annual"), salary.get("max_annual")
        days_ago = job.get("days_ago")
        rows.append({
            "id": job.get("listing_key"),
            "site": "zip_recruiter",
            "job_url": job["job_redirect_url"],
            "title": job.get("title"),
            "company": job.get("company"),
            "location": job.get("location"),
            "date_posted": None if days_ago is None else date.today() - timedelta(days=days_ago),
            # "Full-time · Remote" -> "fulltime", matching JobSpy
            "job_type": (job.get("job_type") or "").split("·")[0].strip().lower().replace("-", "") or None,
            "interval": "yearly" if low or high else None,
            "min_amount": low,
            "max_amount": high,
            "is_remote": job.get("is_remote"),
        })
    df = pd.DataFrame(rows, columns=config.OUTPUT_COLUMNS)
    # The same job gets a different link in each search, so compare listing keys when present
    return df[~df["id"].fillna(df["job_url"]).duplicated()].reset_index(drop=True)


def salary_fits(jobs: pd.DataFrame) -> pd.Series:
    """True for jobs whose yearly pay range overlaps the configured one, or is unknown."""
    low = pd.to_numeric(jobs["min_amount"], errors="coerce").replace(0, float("nan"))
    high = pd.to_numeric(jobs["max_amount"], errors="coerce").replace(0, float("nan"))
    low, high = low.fillna(high), high.fillna(low)  # only one end listed
    # Pay that could not be converted to yearly can't be compared, so it counts as unknown
    unknown = low.isna() | (jobs["interval"] != "yearly")
    fits = pd.Series(True, index=jobs.index)
    if config.MIN_SALARY is not None:
        fits &= high >= config.MIN_SALARY
    if config.MAX_SALARY is not None:
        fits &= low <= config.MAX_SALARY
    return fits | unknown


def title_fits(jobs: pd.DataFrame) -> pd.Series:
    """False for jobs whose title is ruled out by TITLE_DROP_WORDS or TITLE_DROP_UNLESS."""
    titles = jobs["title"].fillna("").astype(str)

    def has_any(words: list[str]) -> pd.Series:
        if not words:
            return pd.Series(False, index=jobs.index)
        pattern = r"\b(?:" + "|".join(map(re.escape, words)) + r")\b"
        return titles.str.contains(pattern, case=False, regex=True)

    drop = has_any(config.TITLE_DROP_WORDS)
    for word, exceptions in config.TITLE_DROP_UNLESS.items():
        drop |= has_any([word]) & ~has_any(exceptions)
    return ~drop


def country_fits(jobs: pd.DataFrame) -> pd.Series:
    """False for jobs whose location ends with one of OTHER_COUNTRIES."""
    last_part = jobs["location"].fillna("").astype(str).str.split(",").str[-1].str.strip().str.casefold()
    return ~last_part.isin([name.casefold() for name in config.OTHER_COUNTRIES])


def pending(jobs: pd.DataFrame) -> pd.Series:
    """True for ZipRecruiter jobs that still need a description and pass today's filters."""
    waiting = (jobs["site"] == "zip_recruiter") & jobs["description_status"].isin(PENDING)
    return waiting & country_fits(jobs) & salary_fits(jobs) & title_fits(jobs)


def _save_state(state: dict) -> None:
    try:
        path = config.RUN_DIR / f"{state['run_id']}.json"
        path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    except OSError:  # e.g. OneDrive has the file locked; the in-memory copy is still right
        log.warning("could not save run state", exc_info=True)


def _save_csv(jobs: pd.DataFrame, state: dict) -> None:
    path = config.OUTPUT_DIR / f"output_{state['run_id']}.csv"
    try:
        jobs.to_csv(path, index=False, encoding="utf-8-sig")
    except PermissionError:  # open in Excel
        path = path.with_stem(path.stem + f"_{datetime.now():%H%M%S}")
        jobs.to_csv(path, index=False, encoding="utf-8-sig")
    state["csv_path"] = str(path)


def _step(state: dict, text: str) -> None:
    state["step"] = text
    log.info("run %s: %s", state["run_id"], text)
    _save_state(state)


def _block_ends() -> datetime | None:
    """When ZipRecruiter pages may be opened again after a bot check, if that is still ahead."""
    states = [*_runs.values()]
    for path in config.RUN_DIR.glob("*.json"):
        if path.stem not in _runs:
            states.append(json.loads(path.read_text(encoding="utf-8")))
    times = [datetime.fromisoformat(s["blocked_at"]) for s in states if s.get("blocked_at")]
    if not times:
        return None
    ends = max(times) + timedelta(hours=config.BLOCK_COOLDOWN_HOURS)
    return ends if ends > datetime.now() else None


def _search(state: dict, zr_jobs: list[dict], titles: list[str], hours_old: int) -> pd.DataFrame:
    """Search the boards, add the ZipRecruiter jobs, and apply the filters."""
    _step(state, "searching job boards")
    jobs, urls = pd.DataFrame(columns=config.OUTPUT_COLUMNS), []
    searches = state["jobspy"]["searches"]
    if titles:
        jobs, urls = search_jobs(
            titles, hours_old, searches, lambda done, total: _step(state, f"searching job boards ({done}/{total})")
        )
        for s in searches:
            place = "remote" if s["remote"] else s["location"]
            state["errors"] += [f"{s['title']} ({place}): {error}" for error in s["errors"]]
    state["jobspy"]["unique_jobs"] = len(jobs)
    has_text = jobs["description"].fillna("").astype(str).str.strip() != ""
    jobs["description_status"] = has_text.map({True: ziprecruiter.OK, False: ziprecruiter.NOT_FOUND})

    zr = ziprecruiter_rows(zr_jobs)
    zr["description_status"] = ziprecruiter.NOT_FETCHED
    state["ziprecruiter"] |= {"jobs_received": len(zr_jobs), "unique_jobs": len(zr)}
    frames = [df.astype(object) for df in (jobs, zr) if not df.empty]
    jobs = pd.concat(frames, ignore_index=True) if frames else jobs

    # Filter before opening any ZipRecruiter pages, so none are wasted
    # A job that fails several filters is counted under the first one
    keep = pd.Series(True, index=jobs.index)
    for name, fits in (("country", country_fits), ("salary", salary_fits), ("title", title_fits)):
        ok = fits(jobs)
        state["counts"][f"removed_by_{name}"] = int((keep & ~ok).sum())
        keep &= ok
    jobs = jobs[keep].reset_index(drop=True)

    times_found = Counter(url for found in urls for url in found)
    kept = set(jobs["job_url"])
    for search, found in zip(searches, urls):
        search["found_by_no_other_search"] = sum(times_found[url] == 1 for url in found)
        search["kept_after_filters"] = len(found & kept)
    state["ziprecruiter"]["kept_after_filters"] = int((jobs["site"] == "zip_recruiter").sum())
    return jobs


def _fetch(state: dict, jobs: pd.DataFrame) -> None:
    """Fill in up to MAX_PAGES missing ZipRecruiter descriptions, in place."""
    todo = jobs.index[pending(jobs)][: config.MAX_PAGES]
    if todo.empty:
        return
    if ends := _block_ends():
        state["errors"].append(
            f"ZipRecruiter pages were not opened: it showed a bot check recently. Try again after {ends:%Y-%m-%d %H:%M}."
        )
        return
    # setdefault: runs from before this was recorded can still be finished
    pages = state.setdefault("ziprecruiter", {}).setdefault("pages_opened", [])
    try:
        results = ziprecruiter.fetch_descriptions(jobs.loc[todo, "job_url"].tolist())
        for n, (i, (text, status)) in enumerate(zip(todo, results), 1):
            jobs.at[i, "description"] = text or None
            jobs.at[i, "description_status"] = status
            if status != ziprecruiter.NOT_FETCHED:
                pages.append({
                    "time": datetime.now().isoformat(timespec="seconds"),
                    "title": jobs.at[i, "title"],
                    "company": jobs.at[i, "company"],
                    "result": status,
                    "description_length": len(text),
                })
            if status == ziprecruiter.BLOCKED:
                state["blocked_at"] = datetime.now().isoformat(timespec="seconds")
                state["errors"].append("ZipRecruiter showed a bot check, so no more of its pages were opened.")
            _step(state, f"fetching ZipRecruiter descriptions ({n}/{len(todo)})")
    except Exception as e:
        log.exception("ZipRecruiter step stopped")
        state["errors"].append(f"ZipRecruiter descriptions stopped: {type(e).__name__}: {e}")


def _execute(state: dict, get_jobs) -> None:
    """Run every step. get_jobs supplies the jobs: a new search, or an earlier run's CSV."""
    try:
        jobs = get_jobs()
        _save_csv(jobs, state)  # checkpoint: a later failure cannot lose the search
        _fetch(state, jobs)
        _save_csv(jobs, state)

        state["counts"] |= {
            "total": len(jobs),
            "by_site": {k: int(v) for k, v in jobs["site"].value_counts().items()},
            "by_description_status": {k: int(v) for k, v in jobs["description_status"].value_counts().items()},
            "descriptions_remaining": int(pending(jobs).sum()),
        }
        state["status"] = "done"
        _step(state, "finished")
    except Exception as e:
        log.exception("run failed")
        state["errors"].append(f"{type(e).__name__}: {e}")
        state["status"] = "failed"
        _save_state(state)


def _launch(state: dict, get_jobs) -> tuple[dict, threading.Thread]:
    """Run in the background. Only one run can be active at a time."""
    with _lock:
        for other in _runs.values():
            if other["status"] == "running":
                raise ToolError(f"Run {other['run_id']} is still in progress; wait for it to finish.")
        state["status"] = "running"
        _runs[state["run_id"]] = state
    _save_state(state)
    thread = threading.Thread(target=_execute, args=(state, get_jobs), daemon=True)
    thread.start()
    return state, thread


def start_run(
    zr_jobs: list[dict], titles: list[str], hours_old: int, zr_searches: list[dict] | None = None
) -> tuple[dict, threading.Thread]:
    """Start a new run. zr_searches is Claude's account of its ZipRecruiter searches; it is only recorded."""
    state = {
        "run_id": f"{datetime.now():%Y-%m-%d_%H-%M-%S}",
        "status": "running",
        "step": "starting",
        "csv_path": None,
        "counts": {},
        "errors": [],
        "jobspy": {
            "sites": config.SITE_NAME,
            "titles": titles,
            "hours_old": hours_old,
            "results_limit_per_search": config.NUM_RESULTS,
            "searches": [],
        },
        "ziprecruiter": {"searches_reported_by_claude": zr_searches or [], "pages_opened": []},
        "filters": {
            "min_salary": config.MIN_SALARY,
            "max_salary": config.MAX_SALARY,
            "title_drop_words": config.TITLE_DROP_WORDS,
            "title_drop_unless": config.TITLE_DROP_UNLESS,
            "other_countries_listed": len(config.OTHER_COUNTRIES),
        },
    }
    return _launch(state, lambda: _search(state, zr_jobs, titles, hours_old))


def summary(state: dict) -> dict:
    """The state without the search details, which are long and rarely needed in the chat."""
    return {k: v for k, v in state.items() if k not in ("jobspy", "ziprecruiter", "filters")}


def unfinished_runs() -> list[dict]:
    """Runs with ZipRecruiter descriptions still to fetch, newest first."""
    found = []
    for run_id in sorted({p.stem for p in config.RUN_DIR.glob("*.json")} | set(_runs), reverse=True):
        state = get_run(run_id)
        if state["status"] == "running" or not state["csv_path"] or not Path(state["csv_path"]).exists():
            continue
        jobs = load_jobs(state)
        waiting = jobs[pending(jobs)]
        if len(waiting):
            found.append({"run_id": run_id, "descriptions_remaining": len(waiting), "titles": waiting["title"].tolist()})
    return found


def finish_run(run_id: str | None = None) -> tuple[dict, threading.Thread]:
    """Fetch the next batch of missing descriptions for a run (default: the newest unfinished one)."""
    if run_id is None:
        unfinished = unfinished_runs()
        if not unfinished:
            raise ToolError("No run has descriptions left to fetch.")
        run_id = unfinished[0]["run_id"]
    if ends := _block_ends():
        raise ToolError(f"ZipRecruiter showed a bot check recently. Try again after {ends:%Y-%m-%d %H:%M}.")
    state = get_run(run_id)
    jobs = load_jobs(state).astype(object)
    if not pending(jobs).any():
        raise ToolError(f"Run {run_id} has no descriptions left to fetch.")
    return _launch(state | {"step": "starting", "errors": []}, lambda: jobs)


def get_run(run_id: str | None = None) -> dict:
    """State of one run, or of the latest. Finished runs survive a server restart."""
    saved = {p.stem: p for p in config.RUN_DIR.glob("*.json")}
    if run_id is None:
        if not saved and not _runs:
            raise ToolError("There are no runs yet.")
        run_id = max([*saved, *_runs])
    if run_id in _runs:
        return dict(_runs[run_id])
    if run_id not in saved:  # also keeps paths out of run_id
        raise ToolError(f"Unknown run_id {run_id!r}.")
    state = json.loads(saved[run_id].read_text(encoding="utf-8"))
    if state["status"] == "running":
        state["status"] = "interrupted"
        state["errors"].append("The server stopped during this run. The CSV, if any, is partial.")
    return state


def load_jobs(state: dict) -> pd.DataFrame:
    if not state["csv_path"] or not Path(state["csv_path"]).exists():
        raise ToolError(f"Run {state['run_id']} has no CSV yet (status: {state['status']}, step: {state['step']}).")
    return pd.read_csv(state["csv_path"], dtype={"id": str}, encoding="utf-8-sig")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    run, worker = start_run([], config.JOB_TITLES, config.HOURS_OLD)
    worker.join()
    print(json.dumps(run, indent=2))
