from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import time
from uuid import UUID

from wasl.shared.kernel.exceptions import AuthenticationError


def _b64url_encode(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).rstrip(b"=").decode("ascii")


def _b64url_decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


class ScryptPasswordHasher:
    """Dependency-free password hashing backed by scrypt."""

    _N = 2**14
    _R = 8
    _P = 1

    def hash(self, password: str) -> str:
        salt = secrets.token_bytes(16)
        digest = hashlib.scrypt(
            password.encode("utf-8"),
            salt=salt,
            n=self._N,
            r=self._R,
            p=self._P,
            dklen=32,
        )
        return f"scrypt${salt.hex()}${digest.hex()}"

    def verify(self, password: str, password_hash: str) -> bool:
        try:
            scheme, salt_hex, digest_hex = password_hash.split("$", 2)
            if scheme != "scrypt":
                return False
            digest = hashlib.scrypt(
                password.encode("utf-8"),
                salt=bytes.fromhex(salt_hex),
                n=self._N,
                r=self._R,
                p=self._P,
                dklen=32,
            )
            return hmac.compare_digest(digest.hex(), digest_hex)
        except (ValueError, TypeError):
            return False


class HmacTokenService:
    """Stateless signed bearer tokens (HMAC-SHA256)."""

    def __init__(self, secret_key: str, ttl_minutes: int = 720) -> None:
        self._secret = secret_key.encode("utf-8")
        self._ttl_seconds = ttl_minutes * 60

    def create_token(self, architect_id: UUID) -> str:
        now = int(time.time())
        payload = {"sub": str(architect_id), "iat": now, "exp": now + self._ttl_seconds}
        body = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
        signature = hmac.new(self._secret, body.encode("ascii"), hashlib.sha256).digest()
        return f"{body}.{_b64url_encode(signature)}"

    def decode_token(self, token: str) -> UUID:
        try:
            body, signature = token.split(".", 1)
            expected = hmac.new(
                self._secret, body.encode("ascii"), hashlib.sha256
            ).digest()
            if not hmac.compare_digest(_b64url_decode(signature), expected):
                raise AuthenticationError("Invalid session token.")
            payload = json.loads(_b64url_decode(body))
            if int(payload.get("exp", 0)) < int(time.time()):
                raise AuthenticationError("Session token has expired.")
            return UUID(payload["sub"])
        except AuthenticationError:
            raise
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            raise AuthenticationError("Malformed session token.") from exc
