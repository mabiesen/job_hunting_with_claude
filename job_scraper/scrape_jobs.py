"""JobSpy searches (Indeed, LinkedIn, ...). Importing this file does not start a search."""
import logging
import time
from collections.abc import Callable

import pandas as pd
from jobspy import scrape_jobs

import config

log = logging.getLogger(__name__)


def search_jobs(
    titles: list[str],
    hours_old: int,
    searches_done: list[dict],
    on_progress: Callable[[int, int], None] = lambda done, total: None,
) -> tuple[pd.DataFrame, list[set[str]]]:
    """Search every title locally and (optionally) remotely.

    Adds a record of each search to searches_done as it finishes. Returns the
    jobs without duplicates, and the job_urls each search found. One failed
    search does not stop the others.
    """
    searches = [(title, loc, False) for loc in config.JOB_LOCATIONS for title in titles]
    if config.SEARCH_REMOTE:
        searches += [(title, "Remote", True) for title in titles]

    frames, urls = [], []
    for i, (title, location, remote) in enumerate(searches):
        if i:
            time.sleep(config.SEARCH_PAUSE_SECONDS)
        label = f"{title} ({'remote' if remote else location})"
        log.info("searching %s", label)
        record = {"title": title, "location": location, "remote": remote, "found": 0, "errors": [], "warnings": []}
        urls.append(set())
        try:
            found = scrape_jobs(
                site_name=config.SITE_NAME,
                search_term=title,
                location=location,
                is_remote=remote,
                results_wanted=config.NUM_RESULTS,
                hours_old=hours_old,
                country_indeed=config.COUNTRY,
                fetch_description=True,  # slower, but some boards need it for descriptions
                enforce_annual_salary=True,
            )
            # JobSpy reports a board that failed here instead of raising
            record["errors"] = [f"{site}: {err}" for site, err in found.attrs.get("errors", {}).items()]
            record["warnings"] = [f"{site}: {warning}" for site, warning in found.attrs.get("warnings", {}).items()]
            found.attrs = {}
            urls[-1] = set(found["job_url"])
            record["found"] = len(urls[-1])
            # At the limit, there were probably more jobs than we asked for
            record["hit_limit"] = bool((found["site"].value_counts() >= config.NUM_RESULTS).any())
            if not found.empty:
                frames.append(found)
        except Exception as e:
            log.exception("search failed: %s", label)
            record["errors"].append(f"{type(e).__name__}: {e}")
        searches_done.append(record)
        on_progress(i + 1, len(searches))

    if not frames:
        return pd.DataFrame(columns=config.OUTPUT_COLUMNS), urls
    jobs = pd.concat(frames, ignore_index=True).drop_duplicates(subset=["job_url"])
    return jobs.reindex(columns=config.OUTPUT_COLUMNS).reset_index(drop=True), urls
