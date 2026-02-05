from __future__ import annotations

import subprocess

import pyperclip


def read_primary_selection() -> str:
    """Read primary selection without modifying clipboard (best effort)."""
    candidates = [
        ["wl-paste", "-p"],
        ["xclip", "-o", "-selection", "primary"],
        ["xsel", "-o", "--primary"],
    ]
    for cmd in candidates:
        try:
            proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
            text = proc.stdout or ""
            if text.strip():
                return text
        except Exception:
            continue
    return ""


def write_clipboard(text: str) -> None:
    pyperclip.copy(text)
