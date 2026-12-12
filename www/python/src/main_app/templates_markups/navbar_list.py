""" """

from __future__ import annotations

from .navbar.mapping import NavLink

main_nav_list = [
    NavLink(
        text="Main Tasks",
        icon="bi-translate",
        # url_endpoint="explorer.main",
        path="/jobs/ncc_to_c",
    ),
    NavLink(
        text="Admins",
        icon="bi-people-fill",
        url_endpoint="admin_panel.dashboard",
        path="/admin_panel",
        for_admins=True,
    ),
    NavLink(
        text="GitHub",
        icon="bi-github",
        static_url="https://github.com/MrIbrahem/NCC2Commons_flask",
        link_target="_blank",
        path="",
    ),
]


__all__ = [
    "main_nav_list",
]
