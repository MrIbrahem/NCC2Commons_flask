"""
Defines the main routes for the application, such as the homepage.
"""

from __future__ import annotations

from ...base import BaseViewsRegistrar
from .auth_route import AuthView
from .main_view import MainView
from .ncc_loader import NccLoaderView
from .profile_view import ProfileView
from .public_jobs_view import PublicJobsRoutesRegistrar

PUBLIC_ROUTE_MODULES: list[type[BaseViewsRegistrar]] = [
    MainView,
    AuthView,
    ProfileView,
    NccLoaderView,
    PublicJobsRoutesRegistrar,
]


__all__ = [
    "PUBLIC_ROUTE_MODULES",
]
