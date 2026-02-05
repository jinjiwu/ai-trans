from __future__ import annotations

import os
import platform
import subprocess
from pathlib import Path


def open_file(path: Path) -> None:
    system = platform.system().lower()
    if system == "windows":
        os.startfile(path)  # type: ignore[attr-defined]
        return
    if system == "darwin":
        subprocess.run(["open", str(path)], check=False)
        return
    subprocess.run(["xdg-open", str(path)], check=False)
