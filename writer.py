"""JSONL writer for scraper output."""
from __future__ import annotations

import json
import logging
from typing import Optional


logger = logging.getLogger("scrape_usajobs.writer")


class JsonlWriter:
    def __init__(self, path: str):
        self.path = path
        self._f = open(self.path, "a", encoding="utf-8")

    def append(self, obj: dict):
        # Write one JSON object per line
        line = json.dumps(obj, ensure_ascii=False)
        self._f.write(line + "\n")
        self._f.flush()

    def close(self):
        try:
            self._f.close()
        except Exception:
            logger.exception("Failed to close writer")
