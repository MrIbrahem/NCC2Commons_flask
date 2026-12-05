""" """

from __future__ import annotations

import logging
from typing import Any

import requests

import wikitextparser as wtp
from . import HttpClient

logger = logging.getLogger(__name__)

NC_COMMONS_API_ENDPOINT = "https://nccommons.org/w/api.php"

FILES_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif")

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

TEST_TEXT = """
== Longitudinal ==
{{Imagestack
|width=850
|title=Radiopaedia case Acute sialadenitis id: 150254 study: 124809
|align=centre
|loop=no
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 1).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 2).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 3).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 5).jpg|
}}
== Transverse ==
{{Imagestack
|width=850
|title=Radiopaedia case Acute sialadenitis id: 150254 study: 124809
|align=centre
|loop=no
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 1).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 2).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 3).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 4).jpg|
|File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg|
}}
[[Category:Sort studies fixed]]
[[Category:Radiopaedia case 150254 Acute sialadenitis|*]]
[[Category:Radiopaedia sets]]
[[Category:Radiopaedia sets ten images]]
"""


class NccTextParser:
    @staticmethod
    def get_files_from_wikilinks(text: str) -> list:
        """ """
        parsed = wtp.parse(text)
        titles: list[Any] = []

        for link in parsed.wikilinks:
            target = link.target
            if target.lower().endswith(FILES_EXTENSIONS) and target.startswith("File:"):
                target = target[5:]
                titles.append(target.strip())

        return titles


class NccApiService:

    def __init__(
        self,
        timeout: int = 60,
        http_client: HttpClient | None = None,
    ) -> None:
        self.timeout = timeout
        self.http_client = http_client or HttpClient(use_session=True, default_timeout=self.timeout)

    def request(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
    ) -> requests.Response:
        """Perform a request to the API."""
        response = self.http_client.request(
            method=method,
            url=NC_COMMONS_API_ENDPOINT,
            params=params,
            data=data,
            allow_redirects=True,
        )
        return response

    def get(self, params: dict[str, Any]) -> dict[str, Any]:
        try:
            response = self.request("GET", params=params)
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
        }
        try:
            response = self.request("GET", params=params)
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            logger.error("Request failed: %s", e)
            return ""

        # "query": { "pages": [ { "revisions": [  "content": ""
        query = data.get("query", {})
        pages = query.get("pages", [])
        if not pages:
            return ""

        revisions = pages[0].get("revisions")
        if not revisions:
            return ""

        content = revisions[0].get("content") or ""
        return content

    def load_files(self, title: str) -> list[str]:
        page_text = self.get_text(title) or TEST_TEXT
        if not page_text:
            return []

        return NccTextParser.get_files_from_wikilinks(page_text)


__all__ = [
    "NccApiService",
]
