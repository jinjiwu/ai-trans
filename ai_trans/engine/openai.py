from __future__ import annotations

import httpx

from .base import Translator


class OpenAITranslator(Translator):
    def __init__(self, api_key: str, model: str = "gpt-4o-mini", timeout: float = 20.0) -> None:
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not self.api_key:
            raise RuntimeError("OpenAI API key missing")

        system = (
            "You are a translation engine. Translate the user text. "
            "Return only the translated text without extra commentary."
        )
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {
                    "role": "user",
                    "content": f"Translate from {source_lang} to {target_lang}:\n{text}",
                },
            ],
            "temperature": 0.2,
        }
        headers = {"Authorization": f"Bearer {self.api_key}"}
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
        return data["choices"][0]["message"]["content"].strip()
