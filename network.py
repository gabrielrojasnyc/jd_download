"""Networking utilities for USAJOBS scraping."""
from __future__ import annotations

import logging
import random
import time
from typing import Optional

import requests


logger = logging.getLogger("scrape_usajobs.network")


class UsajobsSession:
    def __init__(self, delay: float = 1.0, retries: int = 3, user_agent: Optional[str] = None):
        self.delay = delay
        self.retries = retries
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent or "usajobs-scraper/0.1"})

    def _polite_sleep(self):
        # Add jitter
        jitter = random.uniform(0, self.delay)
        total = self.delay + jitter
        time.sleep(total)

    def get_text(self, url: str) -> str:
        attempts = 0
        while True:
            try:
                resp = self.session.get(url, timeout=15)
                resp.raise_for_status()
                # Politeness after success
                self._polite_sleep()
                return resp.text
            except requests.RequestException as e:
                attempts += 1
                logger.warning("Request failed (%d/%d) for %s: %s", attempts, self.retries, url, e)
                if attempts >= self.retries:
                    raise
                time.sleep(2 ** attempts)
