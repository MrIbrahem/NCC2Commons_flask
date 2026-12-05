""" """

from __future__ import annotations

import logging
from typing import Any

from werkzeug.datastructures import ImmutableMultiDict

logger = logging.getLogger(__name__)


class NccFormRequest:
    @staticmethod
    def handle_request_form(form: ImmutableMultiDict) -> dict[str, Any]:
        review_files = form.get("review_files", "0").strip()

        data = form.to_dict()
        if review_files == "1":
            data["files"] = form.getlist("files")

        return data


__all__ = [
    "NccFormRequest",
]
