# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

from gi.repository import Adw, Gtk

from core import i18n
from core.logs import list_logs, read_log
from suite_common.steam_status_widget import steam_status_label


class LogsPage(Gtk.Paned):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL)
        self._window = window
        self.set_vexpand(True)

        left = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        left.set_margin_top(16)
        left.set_margin_bottom(16)
        left.set_margin_start(16)
        left.set_size_request(320, -1)

        intro = Gtk.Label(label=i18n.t("logs_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        left.append(intro)
        howto = Gtk.Label(label=i18n.t("logs_howto"))
        howto.set_wrap(True)
        howto.set_xalign(0)
        howto.add_css_class("dim-label")
        left.append(howto)
        left.append(steam_status_label())

        refresh = Gtk.Button(label=i18n.t("refresh"))
        refresh.connect("clicked", self._refresh)
        left.append(refresh)

        self._list = Gtk.ListBox()
        self._list.add_css_class("boxed-list")
        self._list.connect("row-selected", self._on_select)
        scroll_left = Gtk.ScrolledWindow()
        scroll_left.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll_left.set_vexpand(True)
        scroll_left.set_child(self._list)
        left.append(scroll_left)

        right = Gtk.ScrolledWindow()
        right.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        right.set_vexpand(True)
        right.set_margin_top(16)
        right.set_margin_bottom(16)
        right.set_margin_end(16)
        self._viewer = Gtk.TextView()
        self._viewer.set_editable(False)
        self._viewer.set_monospace(True)
        self._viewer.set_wrap_mode(Gtk.WrapMode.NONE)
        right.set_child(self._viewer)
        self.set_start_child(left)
        self.set_end_child(right)
        self.set_resize_start_child(False)
        self._refresh(None)

    def _refresh(self, _btn: Gtk.Button | None) -> None:
        while child := self._list.get_first_child():
            self._list.remove(child)
        for path in list_logs():
            row = Gtk.ListBoxRow()
            row.log_path = path
            label = Gtk.Label(label=str(path), xalign=0)
            label.set_margin_top(8)
            label.set_margin_bottom(8)
            label.set_margin_start(8)
            label.set_margin_end(8)
            label.set_ellipsize(True)
            row.set_child(label)
            self._list.append(row)

    def _on_select(self, _list: Gtk.ListBox, row: Gtk.ListBoxRow | None) -> None:
        if row is None:
            return
        path: Path = row.log_path
        try:
            text = read_log(path)
        except OSError as exc:
            text = f"Error: {exc}"
        self._viewer.get_buffer().set_text(text)
