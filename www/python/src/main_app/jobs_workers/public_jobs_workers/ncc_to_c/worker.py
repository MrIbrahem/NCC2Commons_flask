"""
Worker module for job_sample.
"""

from __future__ import annotations

import logging
from pathlib import Path

from ....clients.ncc_files import NccApiService
from ....database import SESSION_VAR
from ....jobs import BaseObjectsJobWorker, JobsRunner
from .files_processor import NccFilesProcessor
from .objects import (
    FilesProcessedItem,
    NCCommonsFilesObject,
    StageDetail,
)

logger = logging.getLogger(__name__)


class ImportNCCommonsFilesWorker(BaseObjectsJobWorker[NCCommonsFilesObject]):
    """
    Worker for copying SVG translations from a main file to its versions.
    """

    JOB_TYPE: str = "ncc_to_c"

    def __init__(
        self,
        data: JobsRunner,
        session: SESSION_VAR | None = None,
        *,
        output_dir: Path | None = None,
        ncc_files_service: NccFilesProcessor | None = None,
        ncc_api_service: NccApiService | None = None,
    ) -> None:
        super().__init__(data, session=session)

        self.output_dir = output_dir or self.app_settings.paths.flask_data_dir / "download_files"

        self.upload_files = False  # self.args.get("upload", "0").strip() == "1"

        self.ncc_api_service = ncc_api_service or NccApiService()
        self.ncc_files_service = ncc_files_service or NccFilesProcessor(
            commons_site=self._site,  # pyright: ignore[reportArgumentType]
            output_dir=self.output_dir,
            ncc_api_service=self.ncc_api_service,
            upload_files=self.upload_files,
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

    def _stage_load_files(self, stage: StageDetail) -> bool:
        stage.status = "running"

        # One File mode
        file = self.args.get("file", "")
        if file:
            files = [file]
            self.result.files = files
            stage.status = "completed"
            stage.message = f"Found {len(files)} files"
            return True

        # ----------------------------------------------
        review_files = self.args.get("review_files", "0").strip()
        files = self.args.get("files", [])

        if review_files == "1" and not files:
            self.log_errors("No files selected")
            self.result.status = "skipped"
            stage.skipped("No files selected")
            return False

        if not self.result.title:
            self.result.failed("No title selected")
            stage.failed("No title selected")
            return False

        if review_files == "0":
            files = self.ncc_api_service.load_files(self.result.title)

        if not files:
            self.log_errors("No files found")
            self.result.status = "skipped"
            stage.status = "skipped"
            return False

        self.result.files = files
        stage.status = "completed"
        stage.message = f"Found {len(files)} files"
        return True

    def process(self) -> NCCommonsFilesObject:
        """Execute the full pipeline."""

        # ----------------------------------------------
        # Stage 1: load files
        stage = self.result.stages.load_files
        if self._stage_load_files(stage) is False:
            return self.result

        self.save_progress()

        # ----------------------------------------------
        commons_site = self.get_site("commons.wikimedia.org")

        if not commons_site:
            self.log_no_site_error()
            return self.result

        self.ncc_files_service.commons_site = commons_site
        self.ncc_files_service.upload_service.site = commons_site

        # ----------------------------------------------
        # Stage 2: process files
        self.process_files(self.result.files)

        return self.result

    def process_files(self, files: list[str]) -> None:
        per_item = self.get_priority(len(files))

        self.result.summary.total = len(files)
        for n, file in enumerate(files, start=1):
            if self.is_cancelled():
                break

            logger.info("Job %s: Processing %d/%d: %s", self.job_id, n, len(files), file)

            file_info = FilesProcessedItem(title=file)

            ok = self.ncc_files_service.process_one_file(file_info)
            self.result.update_status(file_info)

            if ok and self.check_cancel_db_periodic():
                logger.info("Job %s: Cancelled due to periodic check", self.job_id)
                break

            if n == 1 or n % per_item == 0:
                self.save_progress()


__all__ = [
    "ImportNCCommonsFilesWorker",
]
