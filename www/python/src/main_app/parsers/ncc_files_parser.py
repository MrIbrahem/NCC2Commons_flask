""" """

from __future__ import annotations

import logging
import re
from typing import Any

import wikitextparser as wtp

logger = logging.getLogger(__name__)

FILES_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif")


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

    @staticmethod
    def get_imagestack_titles(text: str, filter_duplicates: bool = True, with_prefix: bool = False) -> list[str]:
        # Parse the text using wikitextparser
        parsed = wtp.parse(text)

        # --- Extract all file names from {{Imagestack|...}}
        titles: list[Any] = []

        for tpl in parsed.templates:
            if tpl.name.strip().lower() == "imagestack":
                # Find all filenames inside this template
                extensions = "|".join(FILES_EXTENSIONS).replace(".", r"\.")
                matches = re.findall(rf"File:([^\n|!]+(?:{extensions}))", tpl.string, flags=re.I)

                titles.extend(m.strip() for m in matches)

        if filter_duplicates:
            titles = list(set(titles))

        if with_prefix:
            titles = [f"File:{title}" for title in titles]

        return titles


__all__ = [
    "NccTextParser",
]
