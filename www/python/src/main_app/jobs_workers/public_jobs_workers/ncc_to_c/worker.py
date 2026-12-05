"""
Worker module for job_sample.
"""

from __future__ import annotations

import logging
from pathlib import Path

from ....jobs.base_worker import BaseObjectsJobWorker
from ....jobs.objects import JobsRunner

from .objects import (
    NCCommonsFilesObject,
    FilesProcessedItem,
)
from ....api_services.clients.ncc_files import NccApiService, NC_COMMONS_API_ENDPOINT
from .files_processor import NccFilesProcessor

logger = logging.getLogger(__name__)


class ImportNCCommonsFilesWorker(BaseObjectsJobWorker[NCCommonsFilesObject]):
    """
    Worker for copying SVG translations from a main file to its versions.
    """

    JOB_TYPE: str = "ncc_to_c"

    def __init__(
        self,
        data: JobsRunner,
        *,
        output_dir: Path | None = None,
        files_processor: NccFilesProcessor | None = None,
    ) -> None:
        super().__init__(data)

        self.output_dir = output_dir or self.app_settings.paths.flask_data_dir / "download_files"

        self.files_processor = files_processor or NccFilesProcessor(
            self.job_id,
            self._site,  # pyright: ignore[reportArgumentType]
            self.args,
            output_dir=self.output_dir,
        )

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

        self.save_progress()

        # ----------------------------------------------
        if not self._check_site(log_error=False):
            self.log_no_site_error()
            return self.result

        self.files_processor.site = self.site
        self.files_processor.upload_service.site = self.site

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

            ok = self.files_processor.process_one_file(file_info)
            self.result.update_status(file_info)

            if ok and self.check_cancel_db_periodic():
                logger.info("Job %s: Cancelled due to periodic check", self.job_id)
                break

            if n == 1 or n % per_item == 0:
                self.save_progress()


__all__ = [
    "ImportNCCommonsFilesWorker",
]
