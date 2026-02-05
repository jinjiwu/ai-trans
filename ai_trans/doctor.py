from __future__ import annotations

import os
import shutil
import platform
from pathlib import Path

from .config import get_paths


def _bin_exists(name: str) -> bool:
    return shutil.which(name) is not None


def run_doctor() -> str:
    lines: list[str] = []

    system = platform.system()
    session = os.getenv("XDG_SESSION_TYPE", "")

    lines.append(f"OS: {system}")
    if session:
        lines.append(f"Session: {session}")
        if session.lower() == "wayland":
            lines.append("Selection: requires wl-clipboard (wl-paste -p) on Wayland")
    else:
        lines.append("Session: unknown")

    # Desktop info (optional)
    if system.lower() == "linux":
        desktop = os.getenv("XDG_CURRENT_DESKTOP", "") or os.getenv("DESKTOP_SESSION", "")
        if desktop:
            lines.append(f"Desktop: {desktop}")

    # Notification dependencies (Linux)
    if system.lower() == "linux":
        has_dbus = _bin_exists("dbus-send")
        lines.append(f"Notify: dbus-send={'yes' if has_dbus else 'no'}")

    # Clipboard backends
    lines.append(f"Clipboard: pyperclip installed")
    if system.lower() == "linux":
        lines.append(f"Clipboard tools: xclip={'yes' if _bin_exists('xclip') else 'no'}, xsel={'yes' if _bin_exists('xsel') else 'no'}, wl-copy={'yes' if _bin_exists('wl-copy') else 'no'}")

    paths = get_paths()
    lines.append(f"Config: {paths.config_file}")
    lines.append(f"Log: {paths.log_file}")

    return "\n".join(lines)
