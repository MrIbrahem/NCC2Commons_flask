"""
Worker module for job_sample.
"""

from __future__ import annotations

import logging
import time
from typing import Any

from werkzeug.datastructures import ImmutableMultiDict

from ....jobs.base_worker import BaseObjectsJobWorker
from ....jobs.objects import JobsRunner
from .objects import (
    ExtractFilesTranslationsObject,
)

logger = logging.getLogger(__name__)


class SamplesWorker(BaseObjectsJobWorker[ExtractFilesTranslationsObject]):
    """
    Worker for copying SVG translations from a main file to its versions.
    """

    JOB_TYPE: str = "ncc_to_c"

    def __init__(self, data: JobsRunner) -> None:
        super().__init__(data)

    def create_result(self):
        return ExtractFilesTranslationsObject(
            job_id=self.job_id,
            args=self.args,
        )

    # ------------------
    # Public API
    # ------------------

    def process(self) -> ExtractFilesTranslationsObject:
        """Execute the full pipeline."""
        # ----------------------------------------------
        # Stage x: do something
        time.sleep(10)
        return self.result

    @staticmethod
    def handle_request_form(form: ImmutableMultiDict) -> dict[str, Any]:
        data = form.to_dict()
        data["files"] = form.getlist("files")
        return data


__all__ = [
    "SamplesWorker",
]
