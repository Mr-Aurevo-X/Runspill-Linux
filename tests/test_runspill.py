# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

import pytest

from core.logs import read_log
from suite_common import host_probe


def test_read_log_returns_tail_only(tmp_path: Path) -> None:
    log = tmp_path / "steam-123.log"
    log.write_text("".join(f"line {i}\n" for i in range(100_000)))
    text = read_log(log, max_bytes=1000)
    assert len(text.encode()) <= 1000
    assert text.endswith("line 99999\n")
    assert text.startswith("line ")  # no partial first line


@pytest.mark.parametrize("host", ["1.1.1.1", "example.org", "::1", "fe80::1", "my-host.lan"])
def test_valid_ping_targets(host: str) -> None:
    assert host_probe.valid_ping_target(host)


@pytest.mark.parametrize("host", ["", "-f", "--help", "a b", "1.1.1.1;reboot", "$(id)", "-c999999 1.1.1.1"])
def test_ping_rejects_option_injection(host: str, monkeypatch: pytest.MonkeyPatch) -> None:
    called = []
    monkeypatch.setattr(host_probe, "_host_command", lambda argv, timeout=10: called.append(argv) or (True, ""))
    ok, _ = host_probe.ping_host(host)
    assert not ok and not called


def test_ping_argv_has_separator(monkeypatch: pytest.MonkeyPatch) -> None:
    seen = []
    monkeypatch.setattr(host_probe, "_host_command", lambda argv, timeout=10: seen.append(argv) or (True, "ok"))
    host_probe.ping_host("1.1.1.1")
    assert seen[0][-2:] == ["--", "1.1.1.1"]
