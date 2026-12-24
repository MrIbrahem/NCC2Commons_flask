""" """

from __future__ import annotations

import logging

from flask import (
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from ....clients import NccApiService
from ...base import BaseMethodView, BaseViewsRegistrar, RouteResponse

logger = logging.getLogger(__name__)


class Ncc2cLoaderView(BaseMethodView):
    template = "jobs_templates/public/ncc_to_c/files_loader.html"
    VIEW_NAME = "index"
    VIEW_PATH = "/"

    def get(self) -> RouteResponse:
        title = request.args.get("title", "").strip()
        files = NccApiService().load_files(title)

        return render_template(
            self.template,
            files=files,
        )

    def post(self):
        form = request.form
        title = form.get("title", "").strip()
        review_files = form.get("review_files", "0").strip()
        if not title:
            flash("Title is required", "warning")
            return redirect(request.referrer)

        files = NccApiService().load_files(title)
        if not files:
            flash("No files founded", "error")

        if review_files == "0":
            # Preserve POST method and request body during redirect
            return redirect(url_for("public_jobs.start_job", job_type="ncc_to_c"), code=307)

        return render_template(
            self.template,
            form=form,
            files=files,
        )


class Ncc2cOneFileLoaderView(BaseMethodView):
    template = "one_file_load.html"
    VIEW_NAME = "by_file"
    VIEW_PATH = "/by_file/<path:filename>"

    def get(self, filename: str) -> str:
        return render_template(
            self.template,
            filename=filename,
        )


class NccLoaderView(BaseViewsRegistrar):
    """Registrar for ncc loader views."""

    NAME = "nccloader"
    URL_PREFIX = "/ncc_loader"

    view_funcs = [
        Ncc2cLoaderView,
        Ncc2cOneFileLoaderView,
    ]


__all__ = [
    "NccLoaderView",
]
