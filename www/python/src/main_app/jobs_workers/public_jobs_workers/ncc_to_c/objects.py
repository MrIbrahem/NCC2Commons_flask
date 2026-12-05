"""
Objects for job_sample worker.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from ....jobs.shared_objects import Summary, SharedworkerObject, SharedMapToJson


@dataclass
class StageDetail(SharedMapToJson):
    name: str = ""
    status: str = "pending"
    message: str = ""
    data: Any = None


@dataclass
class Stages(SharedMapToJson):
    load_files: StageDetail = field(
        default_factory=lambda: StageDetail(name="files", message="Getting files"),
    )
    processfiles: StageDetail = field(
        default_factory=lambda: StageDetail(name="processfiles", message="process Files"),
    )


@dataclass
class StepResult(SharedMapToJson):
    result: bool | None = None
    msg: str = ""
    details: dict[str, Any] | None = None

    def _update(self, result: bool | None | str = "z", msg: str = "", details: dict[str, Any] | None = None) -> None:

        if result is None or isinstance(result, bool):
            self.result = result

        if msg:
            self.msg = msg

        if details:
            self.details = details


@dataclass
class FileSteps(SharedMapToJson):
    download: StepResult = field(default_factory=lambda: StepResult())
    upload: StepResult = field(default_factory=lambda: StepResult())


@dataclass
class FilesProcessedItem(SharedMapToJson):
    title: str
    file_path: str | None = None
    status: str = "pending"
    error: str | None = None
    steps: FileSteps = field(default_factory=lambda: FileSteps())
    is_mapping_merged: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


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
    "StepResult",
    "FilesProcessedItem",
    "NCCommonsFilesObject",
]
