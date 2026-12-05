""" """

from __future__ import annotations

import logging
import re
from typing import Any

import wikitextparser as wtp

logger = logging.getLogger(__name__)

FILES_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif")

TEMPTY_INFORMATION_TEMPLATE = """{{Information
|Description =
* Radiopaedia case ID:
* Image ID:
* Plane projection:
* modality:
|Date =
|Source =
|Author =
|Permission = http://creativecommons.org/licenses/by-nc-sa/3.0/
}}"""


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

    @staticmethod
    def create_file_text(wikitext: str, nccommons_url: str) -> str:
        information_template = ""

        temp = None
        parsed = wtp.parse(wikitext)
        for tpl in parsed.templates:
            if tpl.name.strip().lower() == "information":
                temp = tpl
                break

        if temp is None:
            temp = wtp.Template(TEMPTY_INFORMATION_TEMPLATE)

        nccommons_link = f"* [{nccommons_url} nccommons.org]"

        # add nccommons_link to `Source` arg
        source_arg = temp.get_arg("Source")
        if source_arg is None:
            temp.set_arg("Source", nccommons_link)
        else:
            source_arg.value = f"{source_arg.value}\n{nccommons_link}"

        information_template = temp.string

        # Remove default CC license if the file is marked as PD-medical
        if "{{PD-medical}}" in information_template:
            information_template = information_template.replace("{{CC-BY-NC-SA-3.0}}", "")

        text = [
            "== {{int:summary}} ==",
            information_template,
            "\n",
            "== {{int:license}} ==",
            "{{PD-medical}}",
            "\n",
            "[[Category:Files imported from NC Commons]]",
        ]

        return "\n".join(text)

    @staticmethod
    def has_information_template(page_text: str) -> bool:
        return "{{information" in page_text.lower()


__all__ = [
    "NccTextParser",
]
