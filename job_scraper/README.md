# Job pipeline

Combines ZipRecruiter jobs found by Claude with JobSpy results (Indeed etc.) in one CSV.

## Use it

1. In the Claude desktop app, start a new Code session in this `job_scraping` folder and approve the
   `job-pipeline` server. Claude starts it from `.mcp.json`; you don't run anything yourself.
2. Make sure the ZipRecruiter connector is on, then ask, for example:
   > Search ZipRecruiter for remote IT Support and Help Desk jobs from the last day, get all the pages,
   > then run them through job-pipeline and show me the best matches.

A Chrome window opens while descriptions are fetched. Leave it alone; it closes by itself.
Closing the Claude session during a run stops the run, but the CSV keeps what was saved so far.

## What a run does

1. Searches the boards in `config.py` for every job title, locally and remotely.
2. Adds the ZipRecruiter jobs, drops jobs in `OTHER_COUNTRIES`, outside your salary range, or with a
   title ruled out by `TITLE_DROP_WORDS` or `TITLE_DROP_UNLESS` (all in `config.py`; jobs with no listed salary or country stay), and
   saves the CSV.
3. Opens up to `MAX_PAGES` ZipRecruiter links to get descriptions, and saves again.

CSVs go to `outputs/`. The log is `outputs/server.log`.

## What each run did

`outputs/runs/<run_id>.json` records the details of a run:

- **`jobspy`**: the sites, titles and limits used, and one entry per search under `searches`:
  - `found`: jobs returned. `hit_limit` means it reached `NUM_RESULTS`, so there were probably more.
  - `found_by_no_other_search`: jobs only this search found in this run
  - `kept_after_filters`: jobs left after the country, salary and title filters
- **`ziprecruiter`**: the searches as Claude reported them, how many jobs were received and kept, and
  every page opened, with its time and result
- **`filters`**: the salary range, dropped title words and size of the country list

## Finishing descriptions later

Jobs past the page limit stay in the CSV as `not_fetched`, and each run records how many remain. Ask Claude:

> Which job-pipeline runs are unfinished?

> Fetch the next batch of remaining descriptions.

Each batch opens up to `MAX_PAGES` more pages and fills in the same CSV. Close the CSV in Excel first;
if it is open, the results are saved to a new file next to it.

After a ZipRecruiter bot check, no ZipRecruiter pages are opened for `BLOCK_COOLDOWN_HOURS`.

## description_status

| Value | Meaning |
|---|---|
| `ok` | Description found |
| `external` | Employer's own site, with no readable description |
| `not_found` | No description on the page or from the job board |
| `blocked` | ZipRecruiter showed a bot check on this job. Can be finished later |
| `not_fetched` | Not opened yet: over the page limit, or after a bot check. Can be finished later |
| `failed` | Page did not load |

## Files

| File | Purpose |
|---|---|
| `config.py` | Titles, locations, boards, filters, page limit, timing |
| `server.py` | The MCP tools: `start_job_run`, `get_run_status`, `get_jobs`, `list_unfinished_runs`, `fetch_remaining_descriptions` |
| `pipeline.py` | Runs the steps in order. Alone: `python pipeline.py` (no ZipRecruiter) |
| `scrape_jobs.py` | JobSpy searches |
| `ziprecruiter.py` | Descriptions. Alone: `python ziprecruiter.py "<link>"` |
