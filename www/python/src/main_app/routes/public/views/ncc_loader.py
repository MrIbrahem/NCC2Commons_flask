""" """

from __future__ import annotations

import logging

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from flask.views import MethodView

from ....clients import NccApiService

logger = logging.getLogger(__name__)


class Ncc2cLoaderView(MethodView):
    template = "jobs_templates/public/ncc_to_c/files_loader.html"
    VIEW_NAME = "index"
    VIEW_PATH = "/"

    def get(self) -> str:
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


class Ncc2cOneFileLoaderView(MethodView):
    template = "one_file_load.html"
    VIEW_NAME = "by_file"
    VIEW_PATH = "/by_file/<path:filename>"

    def get(self, filename: str) -> str:
        return render_template(
            self.template,
            filename=filename,
        )


class NccLoaderView:
    """Registrar for ncc loader views."""

    NAME = "nccloader"
    URL_PREFIX = "/ncc_loader"

    @classmethod
    def register(cls, bp: Blueprint) -> None:
        """Register main URL rules on the provided blueprint."""
        view_funcs = [
            Ncc2cLoaderView,
            Ncc2cOneFileLoaderView,
        ]
        for x in view_funcs:
            bp.add_url_rule(x.VIEW_PATH, view_func=x.as_view(x.VIEW_NAME))


__all__ = [
    "NccLoaderView",
]
