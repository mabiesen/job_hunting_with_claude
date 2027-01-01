"""Get job descriptions for ZipRecruiter links.

Try one link by hand:  python ziprecruiter.py "https://www.ziprecruiter.com/..."
"""
import json
import logging
import re
import sys
import time
from collections.abc import Iterator
from urllib.parse import urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Page, sync_playwright

import config

log = logging.getLogger(__name__)

# Values of description_status
OK = "ok"
EXTERNAL = "external"  # employer's own site, with no readable description
NOT_FOUND = "not_found"  # ZipRecruiter page without a description (often an expired job)
BLOCKED = "blocked"  # ZipRecruiter showed a bot check
FAILED = "failed"  # page did not load
NOT_FETCHED = "not_fetched"  # not opened yet: over the page limit, or after a bot check

BLOCK_TITLES = ("just a moment", "attention required", "access denied", "security check", "are you a robot")


def is_ziprecruiter_url(url: str) -> bool:
    parts = urlsplit(url)
    host = parts.hostname or ""
    return parts.scheme == "https" and (host == "ziprecruiter.com" or host.endswith(".ziprecruiter.com"))


def json_ld_description(soup: BeautifulSoup) -> str:
    """Description from a schema.org JobPosting, which many job sites embed."""
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "", strict=False)
        except json.JSONDecodeError:
            continue
        items = data if isinstance(data, list) else [data]
        items = [sub for item in items if isinstance(item, dict) for sub in item.get("@graph", [item])]
        for item in items:
            if isinstance(item, dict) and "JobPosting" in str(item.get("@type")):
                # Some sites escape the HTML twice, so parse it twice
                text = BeautifulSoup(item.get("description") or "", "html.parser").get_text("\n")
                text = BeautifulSoup(text, "html.parser").get_text("\n", strip=True)
                if text:
                    return text
    return ""


def ziprecruiter_description(soup: BeautifulSoup) -> str:
    """Text of the "Job description" section on a ZipRecruiter page."""
    for heading in soup.find_all(["h2", "h3"]):
        if heading.get_text(strip=True).lower() == "job description":
            text = heading.parent.get_text("\n", strip=True)
            return text[len(heading.get_text(strip=True)):].strip()
    return ""


def fetch_one(page: Page, url: str) -> tuple[str, str]:
    """Return (description, status) for one link."""
    page.goto(url, wait_until="domcontentloaded", timeout=20000)
    deadline = time.monotonic() + config.PAGE_WAIT_SECONDS
    tried_posting_page = False
    while time.monotonic() < deadline:
        try:
            title, html, current = page.title().lower(), page.content(), page.url
        except PlaywrightError:  # page is still redirecting
            page.wait_for_timeout(500)
            continue

        if any(t in title for t in BLOCK_TITLES):
            return "", BLOCKED if is_ziprecruiter_url(current) else EXTERNAL
        soup = BeautifulSoup(html, "html.parser")
        on_ziprecruiter = is_ziprecruiter_url(current)
        text = json_ld_description(soup) or (ziprecruiter_description(soup) if on_ziprecruiter else "")
        if text:
            return text, OK

        # Employer links often open the application form; the posting is one level up
        path = urlsplit(current).path
        if not on_ziprecruiter and not tried_posting_page and re.search(r"/apply/?$", path):
            tried_posting_page = True
            posting = urlsplit(current)._replace(path=re.sub(r"/apply/?$", "", path)).geturl()
            page.goto(posting, wait_until="domcontentloaded", timeout=20000)
            deadline = time.monotonic() + config.PAGE_WAIT_SECONDS
            continue
        page.wait_for_timeout(500)
    return "", NOT_FOUND if is_ziprecruiter_url(page.url) else EXTERNAL


def fetch_descriptions(urls: list[str]) -> Iterator[tuple[str, str]]:
    """Yield (description, status) for each link, in order, using one browser.

    If ZipRecruiter itself shows a bot check, the remaining links are skipped.
    """
    if not urls:
        return
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=config.HEADLESS)
        try:
            context = browser.new_context(viewport={"width": 1280, "height": 800}, locale="en-US")
            context.route("**/*.{png,jpg,jpeg,webp,svg,woff,woff2,mp4}", lambda route: route.abort())
            stopped = False
            for i, url in enumerate(urls):
                if stopped:
                    yield "", NOT_FETCHED
                    continue
                if i:
                    time.sleep(config.PAGE_PAUSE_SECONDS)
                page = context.new_page()
                try:
                    text, status = fetch_one(page, url)
                    stopped = status == BLOCKED
                except PlaywrightError as e:
                    log.warning("could not load %s: %s", url[:80], str(e).splitlines()[0])
                    text, status = "", FAILED
                finally:
                    page.close()
                yield text, status
        finally:
            browser.close()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not is_ziprecruiter_url(sys.argv[1]):
        sys.exit('Usage: python ziprecruiter.py "https://www.ziprecruiter.com/..."')
    sys.stdout.reconfigure(encoding="utf-8")
    description, result = next(fetch_descriptions([sys.argv[1]]))
    print(f"status: {result}\n\n{description}")
