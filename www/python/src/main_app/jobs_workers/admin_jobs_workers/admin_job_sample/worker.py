"""
Worker module for collecting main files for templates.

"""

from __future__ import annotations

import logging

from mwclient.client import Site

from ....jobs.base_worker import BaseObjectsJobWorker
from ....jobs.objects import JobsRunner
from .objects import CollectTemplatesDataWorkerObject

logger = logging.getLogger(__name__)


class CollectMainFilesWorker(BaseObjectsJobWorker):
    """Worker for collecting main files for templates."""

    JOB_TYPE: str = "admin_job_sample"

    def __init__(self, data: JobsRunner) -> None:
        super().__init__(data)

    def create_result(self):
        """Create and return the specific result object instance."""
        return CollectTemplatesDataWorkerObject()

    # ------------------------------------------------------------------
    # Public entry-point
    # ------------------------------------------------------------------

    def process(self) -> CollectTemplatesDataWorkerObject:
        """Execute the collection processing logic."""

        return self.result


__all__ = [
    "CollectMainFilesWorker",
]
