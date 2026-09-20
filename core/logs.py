# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

from suite_common.steam_library import proton_log_files


def list_logs(limit: int = 50) -> list[Path]:
    return proton_log_files(limit=limit)


def read_log(path: Path, max_bytes: int = 512_000) -> str:
    data = path.read_bytes()[:max_bytes]
    return data.decode("utf-8", errors="replace")
