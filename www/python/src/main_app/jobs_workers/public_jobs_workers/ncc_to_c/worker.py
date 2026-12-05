"""
Worker module for job_sample.
"""

from __future__ import annotations

import logging
import time

from ....jobs.base_worker import BaseObjectsJobWorker
from ....jobs.objects import JobsRunner

from .objects import (
    NCCommonsFilesObject,
    FilesProcessedItem,
)
from ....api_services.clients import NccApiService

logger = logging.getLogger(__name__)


class ImportNCCommonsFilesWorker(BaseObjectsJobWorker[NCCommonsFilesObject]):
    """
    Worker for copying SVG translations from a main file to its versions.
    """

    JOB_TYPE: str = "ncc_to_c"

    def __init__(self, data: JobsRunner) -> None:
        super().__init__(data)

    def create_result(self) -> NCCommonsFilesObject:
        return NCCommonsFilesObject(
            job_id=self.job_id,  # pyright: ignore[reportArgumentType]
            title=self.args.get("title", ""),
            args=self.args,
        )

    # ------------------
    # Public API
    # ------------------

    def _stage_load_files(self) -> bool:
        # ----------------------------------------------
        review_files = self.args.get("review_files", "0").strip()
        files = self.args.get("files", [])

        if review_files == "1" and not files:
            self.log_errors("No files selected")
            self.result.status = "skipped"
            return False

        if not self.result.title:
            self.log_errors("No title selected")
            self.result.status = "skipped"
            return False

        if review_files == "0":
            files = NccApiService().load_files(self.result.title)

        if not files:
            self.log_errors("No files found")
            self.result.status = "skipped"
            return False

        self.result.files = files
        return True

    def process(self) -> NCCommonsFilesObject:
        """Execute the full pipeline."""

        # ----------------------------------------------
        # Stage 1: load files
        if not self._stage_load_files():
            return self.result

        # ----------------------------------------------
        # Stage 2: process files
        self.process_files(self.result.files)

        return self.result

    def process_files(self, files: list[str]) -> None:
        per_item = self.get_priority(len(files))

        for n, file in enumerate(files, start=1):
            if self.is_cancelled():
                break

            logger.info("Job %s: Processing %d/%d: %s", self.job_id, n, len(files), file)

            file_info = FilesProcessedItem(title=file)

            ok = self.files_processor.process_one_item(file_info)
            self.result.update_status(file_info)

            if ok and self.check_cancel_db_periodic():
                logger.info("Job %s: Cancelled due to periodic check", self.job_id)
                break

            if n == 1 or n % per_item == 0:
                self.save_progress()


__all__ = [
    "ImportNCCommonsFilesWorker",
]
