""" """

from __future__ import annotations

import logging
from typing import Any

from werkzeug.datastructures import ImmutableMultiDict
from ....api_services.ncc_files import NccApiService

logger = logging.getLogger(__name__)


class NccFormRequest:
    @staticmethod
    def handle_request_form(form: ImmutableMultiDict) -> dict[str, Any]:
        title = form.get("title", "").strip()
        review_files = form.get("review_files", "0").strip()

        data = form.to_dict()
        if review_files == "0":
            data["files"] = NccApiService.load_files(title)
        else:
            data["files"] = form.getlist("files")

        return data


__all__ = [
    "NccFormRequest",
]
