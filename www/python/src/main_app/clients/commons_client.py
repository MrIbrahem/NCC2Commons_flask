"""Low-level Wikimedia Commons download utilities.

This module provides the core HTTP download functionality for fetching
files from Wikimedia Commons. It serves as the foundation for higher-level
download functions used across the application.
"""

from __future__ import annotations

import logging
from typing import Any

import requests

from .http_client.http_client import HttpClient

logger = logging.getLogger(__name__)

# Define API endpoint and parameters
COMMONS_API_ENDPOINT = "https://commons.wikimedia.org/w/api.php"


class CommonsSession:
    def __init__(
        self,
        timeout: int = 60,
        http_client: HttpClient | None = None,
        api_endpoint: str | None = None,
    ) -> None:
        self.timeout = timeout
        self.http_client = http_client or HttpClient(use_session=True, default_timeout=self.timeout)
        self.api_endpoint = api_endpoint or COMMONS_API_ENDPOINT

    def get(self, params: dict[str, Any]) -> dict[str, Any]:
        try:
            response = self.request("GET", params=params)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error("Request failed: %s", e)
            raise

    def post(self, data: dict[str, Any]) -> dict[str, Any]:
        try:
            response = self.request("POST", data=data)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error("Request failed: %s", e)
            raise

    def request(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        url: str | None = None,
    ) -> requests.Response:
        """Perform a request to the Commons API.

        Args:
            params: Parameters to pass to the Commons API.
            session: Pre-configured requests Session with appropriate headers
                (User-Agent, etc.).
        Returns:
            Response from the Commons API.
        """
        if url is None:
            url = self.api_endpoint

        response = self.http_client.request(
            method=method,
            url=url,
            params=params,
            data=data,
            allow_redirects=True,
        )
        return response


__all__ = [
    "CommonsSession",
]
