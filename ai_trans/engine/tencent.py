from __future__ import annotations

import datetime
import hashlib
import hmac
import json
from typing import Dict

import httpx

from .base import Translator


class TencentTranslator(Translator):
    def __init__(
        self,
        secret_id: str,
        secret_key: str,
        region: str = "ap-guangzhou",
        timeout: float = 20.0,
    ) -> None:
        self.secret_id = secret_id
        self.secret_key = secret_key
        self.region = region
        self.timeout = timeout

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not self.secret_id or not self.secret_key:
            raise RuntimeError("Tencent SecretId/SecretKey missing")

        service = "tmt"
        host = "tmt.tencentcloudapi.com"
        endpoint = f"https://{host}"
        action = "TextTranslate"
        version = "2018-03-21"

        payload = {
            "SourceText": text,
            "Source": source_lang if source_lang and source_lang != "auto" else "auto",
            "Target": target_lang,
            "ProjectId": 0,
        }
        payload_json = json.dumps(payload, separators=(",", ":"))

        timestamp = int(datetime.datetime.utcnow().timestamp())
        date = datetime.datetime.utcfromtimestamp(timestamp).strftime("%Y-%m-%d")

        canonical_headers = (
            "content-type:application/json; charset=utf-8\n"
            f"host:{host}\n"
            f"x-tc-action:{action.lower()}\n"
        )
        signed_headers = "content-type;host;x-tc-action"
        hashed_payload = hashlib.sha256(payload_json.encode("utf-8")).hexdigest()
        canonical_request = (
            "POST\n/\n\n"
            f"{canonical_headers}\n"
            f"{signed_headers}\n"
            f"{hashed_payload}"
        )

        algorithm = "TC3-HMAC-SHA256"
        credential_scope = f"{date}/{service}/tc3_request"
        hashed_canonical_request = hashlib.sha256(canonical_request.encode("utf-8")).hexdigest()
        string_to_sign = (
            f"{algorithm}\n{timestamp}\n{credential_scope}\n{hashed_canonical_request}"
        )

        def _sign(key: bytes, msg: str) -> bytes:
            return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()

        secret_date = _sign(("TC3" + self.secret_key).encode("utf-8"), date)
        secret_service = _sign(secret_date, service)
        secret_signing = _sign(secret_service, "tc3_request")
        signature = hmac.new(secret_signing, string_to_sign.encode("utf-8"), hashlib.sha256).hexdigest()

        authorization = (
            f"{algorithm} Credential={self.secret_id}/{credential_scope}, "
            f"SignedHeaders={signed_headers}, Signature={signature}"
        )

        headers = {
            "Authorization": authorization,
            "Content-Type": "application/json; charset=utf-8",
            "Host": host,
            "X-TC-Action": action,
            "X-TC-Timestamp": str(timestamp),
            "X-TC-Version": version,
            "X-TC-Region": self.region,
        }

        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(endpoint, headers=headers, content=payload_json)
            resp.raise_for_status()
            data = resp.json()

        if "Response" not in data or "TargetText" not in data["Response"]:
            raise RuntimeError(f"Tencent API error: {data}")
        return data["Response"]["TargetText"].strip()
