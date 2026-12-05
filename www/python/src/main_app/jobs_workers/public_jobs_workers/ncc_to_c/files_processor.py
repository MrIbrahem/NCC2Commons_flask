"""
Worker module for cropping main files and uploading them with (cropped) suffix.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from mwclient.client import Site

from ....api_services import FilesService, MwClientPage, UploadService
from ....api_services.clients.ncc_files import NC_COMMONS_API_ENDPOINT
from .objects import FilesProcessedItem, FileStep

logger = logging.getLogger(__name__)

TEXT_TEMPLATE = """== {{int:summary}} ==
{{Information
}}
== {{int:license}} ==
{{PD-medical}}

[[Category:Files imported from NC Commons]]
"""


class NccFilesProcessor:
    def __init__(
        self,
        job_id: int,
        site: Site,
        args: dict[str, Any],
        output_dir: Path,
        files_service: FilesService | None = None,
        upload_service: UploadService | None = None,
    ) -> None:
        self.job_id = job_id
        self.site = site
        self.args = args

        self.upload_service = upload_service or UploadService(self.site)  # pyright: ignore[reportArgumentType]
        self.files_service = files_service or FilesService(
            api_endpoint=NC_COMMONS_API_ENDPOINT,
        )
        self.output_dir = output_dir

    # ------------------------------------------------------------------
    # Per-template orchestration
    # ------------------------------------------------------------------

    def process_one_file(self, file_info: FilesProcessedItem) -> bool:
        title = file_info.title

        file_page = MwClientPage(title, self.site)

        if file_page.exists():
            file_info.steps.download.skip("Skipped - file already exists on Commons")
            file_info.steps.upload.skip("Skipped - file already exists on Commons")
            return False

        # ----------------------------------
        # Step 1 - Download
        if not self._step_download(file_info):
            return False

        # ----------------------------------
        # Step 2 - Upload
        if not self._step_upload(file_info):
            return False

        file_info.status = "completed"
        return False

    # ------------------------------------------------------------------
    # Individual pipeline steps
    # ------------------------------------------------------------------

    def _step_download(self, info: FilesProcessedItem) -> bool:
        """Download the original file. Returns True on success."""
        step = info.steps.download

        _file_info = self.files_service.get_file_info(info.prefixed_file_title)
        if not _file_info.exists:
            logger.warning("Job %s: Failed to get file info for %s", self.job_id, info.title)
            self._fail(info, step, "Failed to get file info")
            return False

        info.imageinfo = _file_info.imageinfo[0] if _file_info.imageinfo else {}
        logger.info(info.imageinfo)

        file_url = info.imageinfo.get("url")

        if not file_url:
            logger.warning("Job %s: No file URL found for %s", self.job_id, info.title)
            self._fail(info, step, "No file URL found")
            return False

        download_result = self.files_service.download_and_save(
            title=info.title,
            out_dir=self.output_dir,
            file_url=file_url,
            overwrite_download=True,
        )

        if download_result.success is True:
            step.result = True
            step.msg = f"Downloaded to {download_result.path}"
            info.file_path = str(download_result.path)
            return True

        error_msg = download_result.error or "Unknown download error"
        logger.warning("Job %s: Failed to download %s", self.job_id, info.title)

        self._fail(info, step, error_msg)
        return False

    def _step_upload(self, file_info: FilesProcessedItem) -> bool | None:
        """Upload the cropped file. Returns True if upload succeeded or was skipped."""
        upload_step = file_info.steps.upload
        file_name = file_info.prefixed_file_title

        page = MwClientPage(file_name, self.site)

        # TODO: wikitext need to match TEXT_TEMPLATE
        wikitext = page.get_text()
        wikitext += "[[Category:Files imported from NC Commons]]"

        summary = "Import from NC Commons"

        upload_result = self.upload_service.upload_file(
            filename=file_name,
            file_path=Path(file_info.file_path),  # pyright: ignore[reportArgumentType]
            summary=summary,
            description=wikitext,
            new_file=True,
        )

        if upload_result.ok:
            logger.info("Job %s: Successfully uploaded %s", self.job_id, file_info.title)
            upload_step.result = True
            upload_step.msg = f"Uploaded as {file_info.title}"
            file_info.status = "uploaded"

            return True

        if upload_result.existing_file_name or upload_result.error == "skipped":
            logger.warning(
                "Job %s: Skipped upload for %s (file already exists on Commons)",
                self.job_id,
                file_info.title,
            )
            upload_step.skip("Skipped - file already exists on Commons")
            file_info.status = "skipped"

            # Still continue to wikitext updates even if file existed
            return None

        error = upload_result.error or "Unknown upload error"
        logger.warning("Job %s: Failed to upload %s", self.job_id, file_info.title)

        self._fail(file_info, upload_step, error)
        file_info.title = ""
        return False

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _fail(self, info: FilesProcessedItem, step_obj: FileStep, error: str) -> None:
        """Mark a step and the info as failed."""
        step_obj.result = False
        step_obj.msg = error
        info.status = "failed"
        info.error = error


__all__ = [
    "NccFilesProcessor",
]
