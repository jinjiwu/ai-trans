from __future__ import annotations

from typing import Dict

from .base import Translator
from .google import GoogleTranslator
from .openai import OpenAITranslator
from .google_web import GoogleWebTranslator
from .tencent import TencentTranslator


def build_translator(config: Dict) -> Translator:
    engine = config.get("engine", {}).get("default", "openai")
    if engine == "openai":
        cfg = config.get("openai", {})
        return OpenAITranslator(api_key=cfg.get("api_key", ""), model=cfg.get("model", "gpt-4o-mini"))
    if engine == "google":
        cfg = config.get("google", {})
        return GoogleTranslator(
            api_key=cfg.get("api_key", ""),
            project_id=cfg.get("project_id", ""),
            credentials_json=cfg.get("credentials_json", ""),
        )
    if engine == "google_web":
        return GoogleWebTranslator()
    if engine == "tencent":
        cfg = config.get("tencent", {})
        return TencentTranslator(
            secret_id=cfg.get("secret_id", ""),
            secret_key=cfg.get("secret_key", ""),
            region=cfg.get("region", "ap-guangzhou"),
        )
    raise RuntimeError(f"Unknown engine: {engine}")


def list_engines() -> list[str]:
    return ["openai", "google", "google_web", "tencent"]
