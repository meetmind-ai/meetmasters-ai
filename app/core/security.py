import base64
import hashlib
import hmac
import json
import time
from typing import Any

from app.core.config import get_settings

settings = get_settings()


class TokenError(Exception):
    pass


def _b64encode(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).decode("utf-8").rstrip("=")


def _b64decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


def _sign(payload: bytes) -> str:
    return hmac.new(settings.secret_key.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def create_token(subject: str, payload: dict[str, Any], expires_minutes: int) -> str:
    now = int(time.time())
    body = {
        "sub": subject,
        "iat": now,
        "exp": now + expires_minutes * 60,
        "payload": payload,
    }
    body_json = json.dumps(body, separators=(",", ":"), sort_keys=True).encode("utf-8")
    header = {"alg": settings.algorithm, "typ": "JWT"}
    header_json = json.dumps(header, separators=(",", ":"), sort_keys=True).encode("utf-8")
    token = f"{_b64encode(header_json)}.{_b64encode(body_json)}.{_b64encode(_sign(body_json).encode('utf-8'))}"
    return token


def decode_token(token: str) -> dict[str, Any]:
    parts = token.split(".")
    if len(parts) != 3:
        raise TokenError("Invalid token format")
    header_b64, body_b64, sig_b64 = parts
    header_bytes = _b64decode(header_b64)
    body_bytes = _b64decode(body_b64)
    if _b64encode(_sign(body_bytes).encode("utf-8")) != sig_b64:
        raise TokenError("Invalid signature")
    payload = json.loads(body_bytes.decode("utf-8"))
    if int(payload["exp"]) < int(time.time()):
        raise TokenError("Token expired")
    return payload


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    return hash_password(password) == password_hash
