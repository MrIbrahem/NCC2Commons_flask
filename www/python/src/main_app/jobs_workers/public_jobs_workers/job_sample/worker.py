"""
Worker module for job_sample.
"""

from __future__ import annotations

import logging

from ....jobs.base_worker import BaseObjectsJobWorker
from ....jobs.objects import JobsRunner
from .objects import (
    ExtractFilesTranslationsObject,
)

logger = logging.getLogger(__name__)


class SamplesWorker(BaseObjectsJobWorker):
    """
    Worker for copying SVG translations from a main file to its versions.
    """

    def __init__(self, data: JobsRunner) -> None:
        super().__init__(data)
        args = data.args or {}

        self.result: ExtractFilesTranslationsObject = ExtractFilesTranslationsObject(
            job_id=self.job_id,  # pyright: ignore[reportCallIssue]
            args=args,
        )

    # ------------------
    # Public API
    # ------------------

    def get_job_type(self) -> str:
        """Return the job type identifier."""
        return "job_sample"

    def process(self) -> ExtractFilesTranslationsObject:
        """Execute the full pipeline."""
        # ----------------------------------------------
        # Stage x: do something

        return self.result


__all__ = [
    "SamplesWorker",
]
