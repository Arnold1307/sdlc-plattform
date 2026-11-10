"""Laufprotokoll-Validierung und Schritt 8 (simuliertes release.deployed)."""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schema" / "lauf.schema.json"


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def validate_lauf(payload: dict[str, Any]) -> list[str]:
    """Prüft das Laufprotokoll gegen das feste Schema (ohne Extra-Abhängigkeit).

    Gibt eine Liste von Fehlermeldungen zurück; leer = gültig.
    """
    errors: list[str] = []
    if not isinstance(payload, dict):
        return ["root must be object"]

    for key in ("run_id", "trace_id", "finished_at", "steps"):
        if key not in payload:
            errors.append(f"missing {key}")

    for key in ("run_id", "trace_id", "finished_at"):
        value = payload.get(key)
        min_len = 10 if key == "finished_at" else 8
        if value is not None and (not isinstance(value, str) or len(value) < min_len):
            errors.append(f"{key} must be non-empty string")

    steps = payload.get("steps")
    if not isinstance(steps, list) or len(steps) < 1:
        errors.append("steps must be non-empty array")
        return errors

    allowed_status = {"accepted", "failed", "skipped"}
    for index, step in enumerate(steps):
        prefix = f"steps[{index}]"
        if not isinstance(step, dict):
            errors.append(f"{prefix} must be object")
            continue
        for required in ("step", "status", "at"):
            if required not in step:
                errors.append(f"{prefix} missing {required}")
        if "step" in step and (not isinstance(step["step"], str) or not step["step"]):
            errors.append(f"{prefix}.step invalid")
        if "status" in step and step["status"] not in allowed_status:
            errors.append(f"{prefix}.status invalid")
        if "at" in step and (not isinstance(step["at"], str) or len(step["at"]) < 10):
            errors.append(f"{prefix}.at invalid")
        if "http_status" in step and step["http_status"] is not None:
            if not isinstance(step["http_status"], int):
                errors.append(f"{prefix}.http_status must be int|null")
        if "duration_ms" in step and step["duration_ms"] is not None:
            if not isinstance(step["duration_ms"], int) or step["duration_ms"] < 0:
                errors.append(f"{prefix}.duration_ms must be int>=0|null")
        if "event_id" in step and step["event_id"] is not None and not isinstance(step["event_id"], str):
            errors.append(f"{prefix}.event_id must be string|null")
        if "receipt" in step and step["receipt"] is not None and not isinstance(step["receipt"], dict):
            errors.append(f"{prefix}.receipt must be object|null")
        extra = set(step) - {
            "step",
            "status",
            "http_status",
            "duration_ms",
            "detail",
            "event_id",
            "receipt",
            "at",
        }
        if extra:
            errors.append(f"{prefix} unknown fields: {sorted(extra)}")

    extra_root = set(payload) - {"run_id", "trace_id", "finished_at", "steps"}
    if extra_root:
        errors.append(f"unknown root fields: {sorted(extra_root)}")
    return errors


def load_schema_doc() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def simulate_release_deployed(*, trace_id: str, merge_sha: str | None = None) -> dict[str, Any]:
    """Simuliert Ereignis release.deployed (WS-06 Nachweis folgt später)."""
    event_id = str(uuid.uuid4())
    return {
        "step": "release.deployed",
        "status": "accepted",
        "http_status": 200,
        "duration_ms": 0,
        "detail": {
            "event": "release.deployed",
            "simulated": True,
            "mergeSha": merge_sha,
            "note": "WS-06 Nachweis folgt, sobald vorhanden",
        },
        "event_id": event_id,
        "receipt": {
            "eventId": event_id,
            "receiver": "golden-path",
            "status": "ACCEPTED",
            "reason": None,
            "receivedAt": _now(),
            "traceId": trace_id,
        },
        "at": _now(),
    }
