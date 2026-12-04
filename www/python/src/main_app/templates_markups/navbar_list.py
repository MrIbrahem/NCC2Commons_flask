""" """

from __future__ import annotations

from .navbar.mapping import NavDropdown, NavLink

main_nav_list = [
    NavDropdown(
        disabled=True,
        text="Beta",
        icon="bi-filetype-svg",
        dropdown_id="navbarDarkDropdownMenuLink",
        items=[
            NavLink(
                text="Explorer",
                icon="bi-translate",
                url_endpoint="explorer.main",
                path="/Explorer",
            ),
            NavLink(
                text="Translate",
                icon="bi-translate",
                url_endpoint="translate.dashboard",
                path="/translate",
            ),
        ],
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
        static_url="https://github.com/Mdwiki-TD/svg_translate_web",
        link_target="_blank",
        path="",
    ),
]


__all__ = [
    "main_nav_list",
]
