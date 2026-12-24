"""Main routes for the application (homepage and favicon), built on MethodView."""

from __future__ import annotations

import logging

from flask import (
    Blueprint,
    current_app,
    render_template,
    send_from_directory,
)
from flask.wrappers import Response

from ...base import BaseMethodView, BaseViewsRegistrar, RouteResponse

logger = logging.getLogger(__name__)


class IndexView(BaseMethodView):
    """View to handle requests for the main application landing page."""

    VIEW_NAME = "index"
    VIEW_PATH = "/"

    def get(self) -> RouteResponse:
        """Serve the landing page."""
        return render_template(
            "index.html",
        )


class FaviconView(BaseMethodView):
    """View to serve the application favicon."""

    VIEW_NAME = "favicon"
    VIEW_PATH = "/favicon.ico"

    def get(self) -> Response:
        """Stream ``favicon.ico`` from the static folder."""
        return send_from_directory(
            current_app.static_folder,  # pyright: ignore[reportArgumentType]
            "favicon.ico",
            mimetype="image/x-icon",
        )


class MainHealthView(BaseMethodView):
    """Health check endpoint for load balancers and monitoring."""

    VIEW_NAME = "healthz"
    VIEW_PATH = "/healthz"

    def get(self) -> tuple[dict[str, str], int]:
        """Return health status."""
        return {"status": "ok"}, 200


class MainToolinfoView(BaseMethodView):
    """Serve the Toolhub metadata file (toolinfo.json)."""

    VIEW_NAME = "toolinfo"
    VIEW_PATH = "/toolinfo.json"

    def get(self) -> Response:
        """Stream ``toolinfo.json`` from the static folder."""
        return send_from_directory(
            current_app.static_folder,  # pyright: ignore[reportArgumentType]
            "toolinfo.json",
            mimetype="application/json",
        )


class MainView(BaseViewsRegistrar):
    """Registrar for the main application views."""

    NAME = "main"
    URL_PREFIX = ""

    view_funcs = [
        IndexView,
        FaviconView,
        MainHealthView,
        MainToolinfoView,
    ]

    @classmethod
    def register(cls, bp: Blueprint) -> None:
        """Register main URL rules on the provided blueprint."""
        bp.add_url_rule("/ncc_to_c/index.php", view_func=IndexView.as_view("ncc_to_c_index"))
        super().register(bp)


__all__ = [
    "IndexView",
    "FaviconView",
    "MainView",
]
