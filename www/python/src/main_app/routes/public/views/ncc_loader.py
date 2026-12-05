""" """

from __future__ import annotations

import logging

from flask import (
    url_for,
    redirect,
    flash,
    request,
    Blueprint,
    render_template,
)
from flask.views import MethodView
from ....api_services.clients import NccApiService

logger = logging.getLogger(__name__)


class Ncc2cLoaderView(MethodView):

    template = "jobs_templates/public/ncc_to_c/files_loader.html"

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


class NccLoaderView:
    """Registrar for ncc loader views."""

    @staticmethod
    def register(bp: Blueprint) -> None:
        """Register main URL rules on the provided blueprint."""
        bp.add_url_rule("/", view_func=Ncc2cLoaderView.as_view("index"))


__all__ = [
    "NccLoaderView",
]
