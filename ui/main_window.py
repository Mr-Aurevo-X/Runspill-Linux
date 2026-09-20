# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from gi.repository import Adw, Gtk

from suite_common.window_base import BaseMainWindow
from ui.pages.logs_page import LogsPage
from ui.pages.temps_page import NetworkPage, TempsPage


class MainWindow(BaseMainWindow):
    def __init__(self, application: Adw.Application) -> None:
        super().__init__(
            application,
            default_page="logs",
            nav_items=[
                ("logs", "page_logs"),
                ("temps", "page_temps"),
                ("network", "page_network"),
            ],
            page_factory=self._factory,
        )

    def _factory(self, key: str) -> Gtk.Widget:
        if key == "logs":
            return LogsPage(self)
        if key == "temps":
            return TempsPage(self)
        if key == "network":
            return NetworkPage(self)
        raise KeyError(key)
