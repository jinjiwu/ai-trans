from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

from platformdirs import user_config_path, user_log_path, user_state_path

try:
    import tomllib  # py3.11+
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib


APP_NAME = "ai-trans"


@dataclass
class Paths:
    config_file: Path
    log_file: Path


def get_paths() -> Paths:
    config_dir = user_config_path(APP_NAME, appauthor=False)
    log_dir = user_log_path(APP_NAME, appauthor=False)
    state_dir = user_state_path(APP_NAME, appauthor=False)

    # Prefer log_dir; fall back to state dir if log dir is unavailable
    log_dir = log_dir if str(log_dir) else state_dir

    return Paths(
        config_file=Path(config_dir) / "config.toml",
        log_file=Path(log_dir) / "ai-trans.log",
    )


def default_config() -> Dict[str, Any]:
    return {
        "engine": {"default": "openai"},
        "openai": {"api_key": "", "model": "gpt-4o-mini"},
        "google": {"api_key": "", "credentials_json": "", "project_id": ""},
        "google_web": {},
        "tencent": {"secret_id": "", "secret_key": "", "region": "ap-guangzhou"},
        "translate": {"source_lang": "auto", "target_lang": "zh-CN"},
        "output": {"notify": True, "clipboard": True, "restore_clipboard": True},
        "logging": {"max_bytes": 5 * 1024 * 1024, "backup_count": 3},
    }


def load_config() -> Dict[str, Any]:
    paths = get_paths()
    if not paths.config_file.exists():
        ensure_config_exists()
    with paths.config_file.open("rb") as f:
        data = tomllib.load(f)
    return env_override(data)


def ensure_config_exists() -> None:
    paths = get_paths()
    paths.config_file.parent.mkdir(parents=True, exist_ok=True)
    if paths.config_file.exists():
        return
    data = default_config()
    # Write minimal TOML without extra dependencies
    lines = []
    for section, values in data.items():
        lines.append(f"[{section}]")
        for key, value in values.items():
            if isinstance(value, bool):
                v = "true" if value else "false"
            elif isinstance(value, (int, float)):
                v = str(value)
            else:
                v = f'"{value}"'
            lines.append(f"{key} = {v}")
        lines.append("")
    paths.config_file.write_text("\n".join(lines), encoding="utf-8")


def save_config(config: Dict[str, Any]) -> None:
    paths = get_paths()
    paths.config_file.parent.mkdir(parents=True, exist_ok=True)
    # Simple TOML writer for our flat sections
    lines = []
    for section, values in config.items():
        lines.append(f"[{section}]")
        for key, value in values.items():
            if isinstance(value, bool):
                v = "true" if value else "false"
            elif isinstance(value, (int, float)):
                v = str(value)
            else:
                v = f'"{value}"'
            lines.append(f"{key} = {v}")
        lines.append("")
    paths.config_file.write_text("\n".join(lines), encoding="utf-8")


def env_override(config: Dict[str, Any]) -> Dict[str, Any]:
    cfg = dict(config)
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key:
        cfg.setdefault("openai", {})["api_key"] = openai_key
    return cfg
