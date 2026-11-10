"""Passwort-Reset: Token erzeugen, Versand simulieren, abgelaufene Links ablehnen."""

from __future__ import annotations

import hashlib
import secrets
import time
from dataclasses import dataclass


DEFAULT_TTL_SECONDS = 300  # fünf Minuten, vgl. AK-1


@dataclass
class ResetToken:
    token: str
    email: str
    expires_at: float
    used: bool = False


_store: dict[str, ResetToken] = {}
_passwords: dict[str, str] = {}
_outbox: list[tuple[str, str]] = []


def reset_state() -> None:
    """Test-Hilfsmittel: Speicher leeren."""
    _store.clear()
    _passwords.clear()
    _outbox.clear()


def register_user(email: str, password: str) -> None:
    _passwords[email] = password


def request_reset(email: str, *, now: float | None = None, ttl: int = DEFAULT_TTL_SECONDS) -> str:
    """AK-1: erzeugt einen einmaligen Reset-Link und simuliert den Versand."""
    if email not in _passwords:
        raise ValueError(f"unbekannte E-Mail: {email}")
    ts = time.time() if now is None else now
    raw = secrets.token_urlsafe(24)
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    _store[digest] = ResetToken(token=digest, email=email, expires_at=ts + ttl, used=False)
    link = f"https://demo.local/reset?token={digest}"
    _outbox.append((email, link))
    return link


def last_sent_link(email: str) -> str | None:
    for addr, link in reversed(_outbox):
        if addr == email:
            return link
    return None


def validate_token(token: str, *, now: float | None = None) -> bool:
    """True nur bei gültigem, nicht abgelaufenem, unbenutztem Token."""
    entry = _store.get(token)
    if entry is None or entry.used:
        return False
    ts = time.time() if now is None else now
    return ts <= entry.expires_at


def apply_reset(token: str, new_password: str, *, now: float | None = None) -> None:
    """AK-2: setzt Passwort bei gültigem Token; AK-3: lehnt abgelaufene ab."""
    entry = _store.get(token)
    if entry is None or entry.used:
        raise PermissionError("Reset-Link ungültig oder bereits verwendet")
    ts = time.time() if now is None else now
    if ts > entry.expires_at:
        raise PermissionError("Reset-Link abgelaufen")
    if not new_password:
        raise ValueError("neues Passwort darf nicht leer sein")
    _passwords[entry.email] = new_password
    entry.used = True


def check_password(email: str, password: str) -> bool:
    return _passwords.get(email) == password
