from __future__ import annotations

import httpx

from .base import Translator


class GoogleTranslator(Translator):
    def __init__(self, api_key: str, project_id: str = "", credentials_json: str = "", timeout: float = 20.0) -> None:
        self.api_key = api_key
        self.project_id = project_id
        self.credentials_json = credentials_json
        self.timeout = timeout

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not self.api_key:
            raise RuntimeError("Google API key missing (Translation API key required)")
        url = "https://translation.googleapis.com/language/translate/v2"
        params = {"key": self.api_key}
        payload = {
            "q": text,
            "target": target_lang,
        }
        if source_lang and source_lang != "auto":
            payload["source"] = source_lang
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(url, params=params, json=payload)
            resp.raise_for_status()
            data = resp.json()
        return data["data"]["translations"][0]["translatedText"].strip()
