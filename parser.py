"""HTML parsing for USAJOBS job detail pages."""
from __future__ import annotations

from dataclasses import dataclass
import logging
from typing import Optional

from bs4 import BeautifulSoup


logger = logging.getLogger("scrape_usajobs.parser")


@dataclass
class JobData:
    title: str
    summary: str
    duties: str
    qualifications: str
    requirements: str


def _get_text_or_none(soup: BeautifulSoup, selectors: list[str]) -> Optional[str]:
    for sel in selectors:
        node = soup.select_one(sel)
        if node and node.get_text(strip=True):
            return node.get_text(separator="\n", strip=True)
    return None


def parse_job_page(html: str, url: str | None = None) -> Optional[JobData]:
    """Parse the job detail HTML and extract required fields.

    Returns JobData or None if any required field is missing.
    """
    soup = BeautifulSoup(html, "lxml")

    # NOTE: These selectors are best-effort and may need adjustment if USAJOBS changes.
    title = _get_text_or_none(soup, ["h1", "h1.job-title"])
    summary = _get_text_or_none(soup, ["div#JobSummary", "div.usajobs-JobSummary"]) or _get_text_or_none(soup, ["div[class*='summary']"]) 
    duties = _get_text_or_none(soup, ["div#Duties", "div.usajobs-Duties"]) or _get_text_or_none(soup, ["h2:contains('Duties') + div"]) 
    qualifications = _get_text_or_none(soup, ["div#Qualifications", "div.usajobs-Qualifications"]) 
    requirements = _get_text_or_none(soup, ["div#Requirements", "div.usajobs-Requirements"]) 

    missing = [name for name, val in [('title', title), ('summary', summary), ('duties', duties), ('qualifications', qualifications), ('requirements', requirements)] if not val]
    if missing:
        logger.debug("Missing fields %s for %s", missing, url)
        return None

    return JobData(title=title, summary=summary, duties=duties, qualifications=qualifications, requirements=requirements)
