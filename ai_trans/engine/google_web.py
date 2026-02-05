from __future__ import annotations

import httpx

from .base import Translator


class GoogleWebTranslator(Translator):
    """Unofficial Google Translate web endpoint.

    This relies on a public web endpoint and may be rate-limited or change.
    """

    def __init__(self, timeout: float = 20.0) -> None:
        self.timeout = timeout

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        url = "https://translate.googleapis.com/translate_a/single"
        params = {
            "client": "gtx",
            "sl": source_lang if source_lang and source_lang != "auto" else "auto",
            "tl": target_lang,
            "dt": "t",
            "q": text,
        }
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.get(url, params=params)
            resp.raise_for_status()
            data = resp.json()
        # data[0] is list of translated segments: [[translated, original, ...], ...]
        translated = "".join(segment[0] for segment in data[0] if segment and segment[0])
        return translated.strip()
