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


class Ncc2cLoaderView(MethodView):

    template = "jobs_templates/public/ncc_to_c/files_loader.html"

    def get(self) -> str:
        return render_template(
            self.template,
        )

    def post(self):
        form = request.form
        title = form.get("title", "").strip()
        if not title:
            flash("Title is required", "warning")
            return redirect(request.referrer)

        files = []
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
