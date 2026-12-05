""" """

from __future__ import annotations

import logging

from flask import (
    redirect,
    flash,
    request,
    Blueprint,
    render_template,
)
from flask.views import MethodView

logger = logging.getLogger(__name__)


class NccApiService:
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


class Ncc2cLoaderView(MethodView):

    template = "jobs_templates/public/ncc_to_c/files_loader.html"

    def get(self) -> str:
        title = request.args.get("title", "").strip()
        files = NccApiService.load_files(title)

        return render_template(
            self.template,
            files=files,
        )

    def post(self):
        form = request.form
        title = form.get("title", "").strip()
        if not title:
            flash("Title is required", "warning")
            return redirect(request.referrer)

        files = NccApiService.load_files(title)
        if not files:
            flash("No files founded", "error")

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
