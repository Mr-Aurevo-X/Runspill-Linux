# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import threading

from gi.repository import Adw, GLib, Gtk

from core import i18n
from suite_common.host_probe import NO_SENSOR_MESSAGE, ping_host, thermal_summary


class TempsPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("temps_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        hint = Gtk.Label(label=i18n.t("host_probe_hint"))
        hint.set_wrap(True)
        hint.set_xalign(0)
        hint.add_css_class("dim-label")
        self.append(hint)

        refresh = Gtk.Button(label=i18n.t("refresh"))
        refresh.connect("clicked", self._refresh)
        self.append(refresh)

        self._spinner = Gtk.Spinner()
        self.append(self._spinner)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._viewer = Gtk.TextView()
        self._viewer.set_editable(False)
        self._viewer.set_monospace(True)
        scroll.set_child(self._viewer)
        self.append(scroll)

        self._refresh(None)

    def _refresh(self, _btn: Gtk.Button | None) -> None:
        self._spinner.start()
        self._viewer.get_buffer().set_text(i18n.t("loading"))

        def work() -> tuple[bool, str]:
            return thermal_summary()

        def done(ok: bool, text: str) -> None:
            self._spinner.stop()
            if not ok:
                if text == NO_SENSOR_MESSAGE:
                    text = f"{i18n.t('no_sensor')}\n\n{i18n.t('no_sensor_detail')}"
                else:
                    text = f"{i18n.t('probe_failed')}\n\n{text}"
            self._viewer.get_buffer().set_text(text)

        def thread_main() -> None:
            ok, text = work()
            GLib.idle_add(done, ok, text)

        threading.Thread(target=thread_main, daemon=True).start()


class NetworkPage(Gtk.Box):
    def __init__(self, window: Adw.ApplicationWindow) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=16)
        self._window = window
        self.set_margin_top(16)
        self.set_margin_bottom(16)
        self.set_margin_start(16)
        self.set_margin_end(16)
        self.set_vexpand(True)

        intro = Gtk.Label(label=i18n.t("network_intro"))
        intro.set_wrap(True)
        intro.set_xalign(0)
        self.append(intro)

        hint = Gtk.Label(label=i18n.t("host_probe_hint"))
        hint.set_wrap(True)
        hint.set_xalign(0)
        hint.add_css_class("dim-label")
        self.append(hint)

        self._host = Gtk.Entry()
        self._host.set_placeholder_text("1.1.1.1")
        self._host.set_text("1.1.1.1")
        self.append(self._host)

        ping_btn = Gtk.Button(label=i18n.t("ping"))
        ping_btn.add_css_class("suggested-action")
        ping_btn.connect("clicked", self._ping)
        self.append(ping_btn)

        self._spinner = Gtk.Spinner()
        self.append(self._spinner)

        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_vexpand(True)
        self._viewer = Gtk.TextView()
        self._viewer.set_editable(False)
        self._viewer.set_monospace(True)
        scroll.set_child(self._viewer)
        self.append(scroll)

        self._status = Gtk.Label(label="")
        self._status.set_wrap(True)
        self._status.set_xalign(0)
        self._status.add_css_class("dim-label")
        self.append(self._status)

    def _ping(self, _btn: Gtk.Button) -> None:
        host = self._host.get_text().strip()
        if not host:
            self._status.set_text(i18n.t("ping_failed"))
            return
        self._status.set_text(i18n.t("pinging"))
        self._viewer.get_buffer().set_text("")
        self._spinner.start()

        def work() -> tuple[bool, str]:
            return ping_host(host)

        def done(ok: bool, text: str) -> None:
            self._spinner.stop()
            self._status.set_text("")
            if not ok:
                text = f"{i18n.t('ping_failed')}\n\n{text}"
            self._viewer.get_buffer().set_text(text)

        def thread_main() -> None:
            ok, text = work()
            GLib.idle_add(done, ok, text)

        threading.Thread(target=thread_main, daemon=True).start()
