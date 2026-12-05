"""
Worker module for cropping main files and uploading them with (cropped) suffix.
"""

from __future__ import annotations

import logging
from pathlib import Path

from mwclient.client import Site

from ....api_services.clients.ncc_files import NccApiService
from ....parsers.ncc_files_parser import NccTextParser
from ....api_services import FilesService, MwClientPage, UploadService
from ....api_services.clients.ncc_files import NC_COMMONS_API_ENDPOINT
from .objects import FilesProcessedItem, FileStep

logger = logging.getLogger(__name__)


class NccFilesProcessor:
    def __init__(
        self,
        commons_site: Site,
        output_dir: Path,
        ncc_files_service: FilesService | None = None,
        upload_service: UploadService | None = None,
        ncc_api_service: NccApiService | None = None,
        upload_files: bool | None = None,
    ) -> None:
        self.commons_site = commons_site

        self.ncc_files_service = ncc_files_service or FilesService(
            api_endpoint=NC_COMMONS_API_ENDPOINT,
        )
        self.upload_service = upload_service or UploadService(
            self.commons_site,
        )
        self.ncc_api_service = ncc_api_service or NccApiService()

        self.upload_files = upload_files
        self.output_dir = output_dir

    # ------------------------------------------------------------------
    # Per-template orchestration
    # ------------------------------------------------------------------

    def process_one_file(self, file_info: FilesProcessedItem) -> bool:
        file_info.status = "running"

        file_page = MwClientPage(file_info.prefixed_file_title, self.commons_site)

        if file_page.exists():
            file_info.steps.download.skip("Skipped - file already exists on Commons")
            file_info.steps.upload.skip("Skipped - file already exists on Commons")
            file_info.status = "skipped"
            return False

        # ----------------------------------
        # Step 1 - Download
        if self._step_download(file_info) is False:
            return False

        # ----------------------------------
        # Step 2 - Create text
        if self._step_wikitext(file_info) is False:
            return False

        # ----------------------------------
        # Step 3 - Upload
        if not self._step_upload(file_info, file_info._wikitext):
            return False

        file_info.status = "completed"
        return True

    # ------------------------------------------------------------------
    # Individual pipeline steps
    # ------------------------------------------------------------------

    def _step_download(self, info: FilesProcessedItem) -> bool:
        """Download the original file. Returns True on success."""
        step = info.steps.download

        _file_info = self.ncc_files_service.get_file_info(info.prefixed_file_title)
        if not _file_info.exists:
            logger.warning("Failed to get file info for %s", info.title)
            self._fail(info, step, "Failed to get file info")
            return False

        info.imageinfo = _file_info.imageinfo[0] if _file_info.imageinfo else {}
        logger.info(info.imageinfo)

        file_url = info.imageinfo.get("url")

        if not file_url:
            logger.warning("No file URL found for %s", info.title)
            self._fail(info, step, "No file URL found")
            return False

        download_result = self.ncc_files_service.download_and_save(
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
        logger.warning("Failed to download %s", info.title)

        self._fail(info, step, error_msg)
        return False

    def _step_wikitext(self, info: FilesProcessedItem) -> bool:
        step = info.steps.wikitext

        page_text = self.ncc_api_service.get_text(info.prefixed_file_title)
        if not page_text:
            logger.warning("Failed to get page text for %s", info.title)
            self._fail(info, step, "Failed to get page text")
            return False

        if not NccTextParser.has_information_template(page_text):
            logger.warning("Page text for %s does not contain {{Information}}", info.title)
            self._fail(info, step, "Page text does not contain {{Information}}")
            return False

        wikitext = NccTextParser.create_file_text(page_text, info.nccommons_url)
        info._wikitext = wikitext

        step.result = True
        step.msg = "wikitext Created"
        return True

    def _step_upload(self, file_info: FilesProcessedItem, wikitext: str) -> bool | None:
        """Upload the cropped file. Returns True if upload succeeded or was skipped."""
        upload_step = file_info.steps.upload
        file_name = file_info.prefixed_file_title

        if self.upload_files is False:
            upload_step.skip("Skipped - upload_files is False")
            file_info.status = "skipped"
            return None

        summary = "Import from NC Commons"

        upload_result = self.upload_service.upload_file(
            filename=file_name,
            file_path=Path(file_info.file_path),  # pyright: ignore[reportArgumentType]
            summary=summary,
            description=wikitext,
            new_file=True,
        )

        if upload_result.ok:
            logger.info("Successfully uploaded %s", file_info.title)
            upload_step.result = True
            upload_step.msg = f"Uploaded as {file_info.title}"
            file_info.status = "success"
            return True

        if upload_result.existing_file_name or upload_result.error == "skipped":
            logger.warning(
                "Skipped upload for %s (file already exists on Commons)",
                file_info.title,
            )
            upload_step.skip("Skipped - file already exists on Commons")
            file_info.status = "skipped"

            # Still continue to wikitext updates even if file existed
            return None

        error = upload_result.error or "Unknown upload error"
        logger.warning("Failed to upload %s", file_info.title)

        self._fail(file_info, upload_step, error)
        # file_info.title = ""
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
