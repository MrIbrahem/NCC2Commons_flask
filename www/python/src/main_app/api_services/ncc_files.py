""" """

from __future__ import annotations

import logging

from .clients import HttpClient

logger = logging.getLogger(__name__)


class NccApiService:
    DOMAIN = ""
    def __init__(
        self,
        timeout: int = 60,
        http_client: HttpClient | None = None,
    ) -> None:
        self.timeout = timeout
        self.http_client = http_client or HttpClient(use_session=True, default_timeout=self.timeout)

    files = [
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 1).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 2).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 3).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 4).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Longitudinal 5).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 1).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 2).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 3).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 4).jpg",
        "File:Acute sialadenitis (Radiopaedia 150254-124809 Transverse 5).jpg",
    ]

    @staticmethod
    def load_files(title: str) -> list[str]:
        return NccApiService.files


__all__ = [
    "NccApiService",
]
