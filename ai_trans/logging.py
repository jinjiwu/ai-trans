from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from .config import get_paths, load_config


def setup_logging() -> None:
    cfg = load_config()
    log_cfg = cfg.get("logging", {})
    max_bytes = int(log_cfg.get("max_bytes", 5 * 1024 * 1024))
    backup_count = int(log_cfg.get("backup_count", 3))

    paths = get_paths()
    paths.log_file.parent.mkdir(parents=True, exist_ok=True)

    handler = RotatingFileHandler(paths.log_file, maxBytes=max_bytes, backupCount=backup_count)
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler.setFormatter(formatter)

    root = logging.getLogger()
    root.setLevel(logging.INFO)
    root.handlers.clear()
    root.addHandler(handler)
