"""Admin/Coordinator blueprint package."""

from __future__ import annotations

from .admins import AdminView
from .errors_route import CheckErrorsView
from .settings import SettingsRoutes
from .toolforge_jobs_view import ToolforgeJobsView
from .users import UsersRoutes

__all__ = [
    "AdminView",
    "CheckErrorsView",
    "SettingsRoutes",
    "ToolforgeJobsView",
    "UsersRoutes",
]
