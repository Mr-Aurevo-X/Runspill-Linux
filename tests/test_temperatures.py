# SPDX-License-Identifier: GPL-3.0-or-later
"""Temperature probe on fake sysfs trees (never the real /sys of the test machine)."""
from __future__ import annotations

from pathlib import Path

import pytest

from suite_common import host_probe


def _hwmon(root: Path, n: int, name: str, temps: dict[int, tuple[int, str | None]]) -> None:
    d = root / "class" / "hwmon" / f"hwmon{n}"
    d.mkdir(parents=True)
    (d / "name").write_text(name + "\n")
    for index, (milli, label) in temps.items():
        (d / f"temp{index}_input").write_text(f"{milli}\n")
        if label:
            (d / f"temp{index}_label").write_text(label + "\n")


def _zone(root: Path, n: int, kind: str, milli: int) -> None:
    d = root / "class" / "thermal" / f"thermal_zone{n}"
    d.mkdir(parents=True)
    (d / "type").write_text(kind + "\n")
    (d / "temp").write_text(f"{milli}\n")


@pytest.fixture(autouse=True)
def no_nvidia(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(host_probe, "_host_command", lambda argv, timeout=10: (False, "not found"))


def test_hwmon_only_machine_like_amd_with_nct6687(tmp_path: Path) -> None:
    (tmp_path / "class" / "thermal" / "cooling_device0").mkdir(parents=True)  # no thermal_zone*
    _hwmon(tmp_path, 1, "nvme", {1: (42850, "Composite")})
    _hwmon(tmp_path, 2, "k10temp", {1: (58000, "Tctl"), 3: (45000, "Tccd1")})
    _hwmon(tmp_path, 4, "nct6687", {1: (58000, "AMD TSI Addr 98h"), 3: (98000, "Thermistor 15"), 7: (69000, "Thermistor 15")})
    _hwmon(tmp_path, 0, "ps_controller_battery", {})
    ok, text = host_probe.thermal_summary(tmp_path)
    assert ok
    lines = text.splitlines()
    assert lines[0].startswith("CPU") and "Tctl" in lines[0] and "58.0 °C" in lines[0]
    assert any(line.startswith("Disk") and "Composite" in line and "(nvme)" in line for line in lines)
    assert any(line.startswith("Motherboard") and "AMD TSI" in line for line in lines)
    assert "Thermistor 15 (temp3)" in text and "Thermistor 15 (temp7)" in text


def test_missing_label_and_unplugged_sensor(tmp_path: Path) -> None:
    _hwmon(tmp_path, 0, "r8169_0_2500:00", {1: (37000, None), 2: (0, None), 3: (-273000, None)})
    readings = host_probe.hwmon_readings(tmp_path)
    assert [(r.kind, r.label, r.celsius) for r in readings] == [("Network", "temp1", 37.0)]


def test_thermal_zones_only(tmp_path: Path) -> None:
    _zone(tmp_path, 0, "acpitz", 41000)
    _zone(tmp_path, 1, "x86_pkg_temp", 52500)
    ok, text = host_probe.thermal_summary(tmp_path)
    assert ok
    assert "thermal_zone0" in text and "41.0 °C" in text
    assert "thermal_zone1" in text and "52.5 °C" in text


def test_no_sensor_at_all_gives_a_clear_message(tmp_path: Path) -> None:
    (tmp_path / "class" / "thermal").mkdir(parents=True)
    ok, text = host_probe.thermal_summary(tmp_path)
    assert not ok
    assert text == host_probe.NO_SENSOR_MESSAGE
    assert "/sys/class/hwmon" in text and "nvidia-smi" in text


def test_missing_sysfs_tree_is_not_an_error(tmp_path: Path) -> None:
    ok, text = host_probe.thermal_summary(tmp_path / "absent")
    assert not ok and text == host_probe.NO_SENSOR_MESSAGE


def test_nvidia_gpu_from_host_nvidia_smi(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[list[str]] = []

    def fake(argv: list[str], timeout: int = 10) -> tuple[bool, str]:
        seen.append(argv)
        return True, "NVIDIA GeForce RTX 4060, 59.36"

    monkeypatch.setattr(host_probe, "_host_command", fake)
    monkeypatch.setattr(host_probe, "_inside_flatpak", lambda: True)
    ok, text = host_probe.thermal_summary(tmp_path)
    assert ok and text.startswith("GPU") and "NVIDIA GeForce RTX 4060" in text and "59.4 °C" in text
    assert seen == [["nvidia-smi", "--query-gpu=name,temperature.gpu", "--format=csv,noheader,nounits"]]


def test_nvidia_smi_garbage_is_ignored(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(host_probe, "_inside_flatpak", lambda: True)
    monkeypatch.setattr(host_probe, "_host_command", lambda argv, timeout=10: (True, "No devices were found"))
    assert host_probe.nvidia_readings() == []
