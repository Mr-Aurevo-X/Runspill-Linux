# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from pathlib import Path

from suite_common.steam_library import proton_log_files


def list_logs(limit: int = 50) -> list[Path]:
    return proton_log_files(limit=limit)


def read_log(path: Path, max_bytes: int = 512_000) -> str:
    """Return the last `max_bytes` of a log (the useful end), never the whole file."""
    with path.open("rb") as handle:
        handle.seek(0, 2)
        size = handle.tell()
        handle.seek(max(0, size - max_bytes))
        data = handle.read(max_bytes)
    text = data.decode("utf-8", errors="replace")
    if size > max_bytes:
        newline = text.find("\n")
        text = text[newline + 1 :] if newline != -1 else text
    return text
