""" """

from __future__ import annotations

import logging
from typing import Any

import requests

from ..parsers.ncc_files_parser import NccTextParser
from .http_client.http_client import HttpClient

logger = logging.getLogger(__name__)

NC_COMMONS_API_ENDPOINT = "https://nccommons.org/w/api.php"

TEST_FILES = [
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 1).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 2).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 3).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 5).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 1).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 2).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 3).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 4).jpg",
    "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg",
]


class NccApiService:
    def __init__(
        self,
        timeout: int = 60,
        http_client: HttpClient | None = None,
    ) -> None:
        self.timeout = timeout
        self.http_client = http_client or HttpClient(use_session=True, default_timeout=self.timeout)

    def _request(self, params: dict[str, Any]) -> dict[str, Any]:
        try:
            response = self.http_client.request(
                method="GET",
                url=NC_COMMONS_API_ENDPOINT,
                params=params,
                allow_redirects=True,
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error("Request failed: %s", e)
            raise

    @staticmethod
    def test_files(title: str) -> list[str]:
        return TEST_FILES

    def get_text(self, title: str) -> str:
        params = {
            "action": "query",
            "format": "json",
            "prop": "revisions",
            "titles": title,
            "formatversion": "2",
            "rvprop": "content",
            "rvslots": "main",
        }

        try:
            data = self._request(params=params)
        except Exception as e:
            logger.error("Request failed: %s", e)
            return ""

        query = data.get("query", {})
        pages = query.get("pages", [])
        if not pages:
            logger.error("No pages found")
            return ""

        revisions = pages[0].get("revisions")
        if not revisions:
            logger.error("No revisions found")
            return ""

        content = revisions[0].get("slots", {}).get("main", {}).get("content", "")

        logger.debug("Content: %r", len(content))
        return content

    def load_files(self, title: str) -> list[str]:
        logger.debug("Load files from %s", title)

        page_text = self.get_text(title)
        if not page_text:
            logger.error("Page text is empty")
            return TEST_FILES

        return NccTextParser.get_imagestack_titles(page_text)


__all__ = [
    "NccApiService",
]
