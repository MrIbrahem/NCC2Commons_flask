""" """

from __future__ import annotations

import logging
from typing import Any

import wikitextparser as wtp

logger = logging.getLogger(__name__)

FILES_EXTENSIONS = (".jpg", ".jpeg", ".png", ".gif")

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


__all__ = [
    "NccTextParser",
]
