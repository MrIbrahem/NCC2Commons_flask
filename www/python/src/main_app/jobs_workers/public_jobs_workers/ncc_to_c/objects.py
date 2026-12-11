"""
Objects for job_sample worker.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from ....jobs.shared_objects import OneItem, SharedMapToJson, SharedworkerObject, StageDetail, Summary


@dataclass
class Stages(SharedMapToJson):
    load_files: StageDetail = field(
        default_factory=lambda: StageDetail(name="files", message="Getting files"),
    )


@dataclass
class FileStep(SharedMapToJson):
    result: Any = None
    msg: str = ""
    newrevid: int | None = None

    def skip(self, msg: str) -> None:
        self.result = None
        self.msg = msg


@dataclass
class FileSteps(SharedMapToJson):
    download: FileStep = field(default_factory=lambda: FileStep())
    wikitext: FileStep = field(default_factory=lambda: FileStep())
    upload: FileStep = field(default_factory=lambda: FileStep())


@dataclass
class FilesProcessedItem(OneItem):
    file_path: str | None = None
    status: Literal["pending", "running", "success", "skipped", "failed", "completed"] = "pending"
    error: str | None = None
    steps: FileSteps = field(default_factory=lambda: FileSteps())
    imageinfo: dict[str, Any] | None = None
    _wikitext: str = ""

    @property
    def nccommons_url(self) -> str:
        name = self.title.replace(" ", "_").removeprefix("File:")
        return f"https://nccommons.org/wiki/File:{name}"


@dataclass
class NCCommonsFilesObject(SharedworkerObject):
    summary: Summary = field(default_factory=Summary)
    title: str | None = None
    files: list[str] = field(default_factory=list)

    stages: Stages = field(default_factory=Stages)

    files_success: list[FilesProcessedItem] = field(default_factory=list)
    files_skipped: list[FilesProcessedItem] = field(default_factory=list)
    files_failed: list[FilesProcessedItem] = field(default_factory=list)
    files_processed: list[FilesProcessedItem] = field(default_factory=list)

    def update_status(self, info: FilesProcessedItem) -> None:
        """ """
        self.summary.processed += 1

        if info.status in ["pending", "running"]:
            info.status = "completed"

        if info.status == "success":
            self.files_success.append(info)

        elif info.status == "skipped":
            self.files_skipped.append(info)

        elif info.status == "failed":
            self.files_failed.append(info)

        else:
            self.files_processed.append(info)


__all__ = [
    "FilesProcessedItem",
    "NCCommonsFilesObject",
]
