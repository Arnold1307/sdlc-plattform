"""Laufprotokoll-Validierung und Schritt 8 (release.deployed: simuliert oder gegen company-mcp).

Modus per GOLDEN_PATH_RELEASE_MODE: "simulated" (Standard) oder "staging" (echter Aufruf des
Ereignis-Endpunkts POST /api/v1/events, WS-22 T5). Nur Standardbibliothek.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping


SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schema" / "lauf.schema.json"

RELEASE_MODE_ENV = "GOLDEN_PATH_RELEASE_MODE"
RELEASE_MODES = ("simulated", "staging")
DEFAULT_RELEASE_MODE = "simulated"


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


def release_mode(environ: Mapping[str, str]) -> str:
    """Liefert den Modus für Schritt 8; leer = simulated. Unbekannte Werte sind ein Fehler."""
    mode = (environ.get(RELEASE_MODE_ENV) or "").strip() or DEFAULT_RELEASE_MODE
    if mode not in RELEASE_MODES:
        raise ValueError(f"{RELEASE_MODE_ENV}={mode!r} unbekannt (erlaubt: {', '.join(RELEASE_MODES)})")
    return mode


def build_release_deployed_event(
    *,
    trace_id: str,
    release_id: str,
    environment: str,
    commit_from: str,
    commit_to: str,
    image_digest: str,
    merged_tasks: list[str],
) -> dict[str, Any]:
    """sdlc-event/v1 mit event_type release.deployed (Payload vorläufig, siehe sdlc-contracts)."""
    return {
        "event_id": str(uuid.uuid4()),
        "event_type": "release.deployed",
        "occurred_at": _now(),
        "trace_id": trace_id,
        "source": {"system": "golden-path", "instance": "golden-path-local"},
        "payload": {
            "release_id": release_id,
            "environment": environment,
            "commit_range": {"from": commit_from, "to": commit_to},
            "image_digest": image_digest,
            "merged_tasks": list(merged_tasks),
        },
    }


def _json_or_text(raw: bytes) -> Any:
    text = raw.decode("utf-8", errors="replace")
    try:
        return json.loads(text) if text else {}
    except json.JSONDecodeError:
        return text


def post_event(url: str, event: dict[str, Any], *, token: str, tenant_id: str, timeout: float = 10.0) -> tuple[int, Any]:
    """POST eines Ereignisses. Gibt (HTTP-Status, Antwort) zurück; 0 = keine Verbindung."""
    req = urllib.request.Request(
        url,
        data=json.dumps(event).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-Company-Mcp-Token": token,
            "X-SDLC-Tenant-Id": tenant_id,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, _json_or_text(resp.read())
    except urllib.error.HTTPError as exc:
        try:
            return exc.code, _json_or_text(exc.read())
        finally:
            exc.close()
    except (urllib.error.URLError, OSError) as exc:
        return 0, {"error": str(getattr(exc, "reason", exc))}


def _find_detail(results: list[dict[str, Any]], key: str) -> Any:
    for step in reversed(results):
        detail = step.get("detail")
        if isinstance(detail, dict) and detail.get(key):
            return detail[key]
    return None


def release_deployed_staging(
    environ: Mapping[str, str],
    *,
    trace_id: str,
    results: list[dict[str, Any]],
) -> dict[str, Any]:
    """Schritt 8 im Modus staging: sendet release.deployed an company-mcp und liefert den Protokollschritt.

    Fehlende Konfiguration oder ein unbekannter Commit-Bereich brechen ab, bevor es einen Aufruf gibt.
    Das Token erscheint nie im Protokoll.
    """
    started = time.perf_counter()

    def step(status: str, http_status: int, detail: Any, event_id: str | None = None, receipt: dict | None = None) -> dict[str, Any]:
        return {
            "step": "release.deployed",
            "status": status,
            "http_status": http_status,
            "duration_ms": int((time.perf_counter() - started) * 1000),
            "detail": detail,
            "event_id": event_id,
            "receipt": receipt,
            "at": _now(),
        }

    url = (environ.get("COMPANY_MCP_EVENTS_URL") or "").strip()
    token = (environ.get("COMPANY_MCP_SERVICE_TOKEN") or "").strip()
    tenant_id = (environ.get("COMPANY_MCP_TENANT_ID") or "").strip()
    image_digest = (environ.get("GOLDEN_PATH_IMAGE_DIGEST") or "").strip()
    release_id = (environ.get("GOLDEN_PATH_RELEASE_ID") or "").strip()

    missing = [
        name
        for name, value in (
            ("COMPANY_MCP_EVENTS_URL", url),
            ("COMPANY_MCP_SERVICE_TOKEN", token),
            ("COMPANY_MCP_TENANT_ID", tenant_id),
            ("GOLDEN_PATH_IMAGE_DIGEST", image_digest),
            ("GOLDEN_PATH_RELEASE_ID", release_id),
        )
        if not value
    ]
    if missing:
        return step("failed", 0, f"Konfiguration fehlt: {', '.join(missing)}. Kein Aufruf ausgeführt.")

    commit_from = _find_detail(results, "baseSha")
    commit_to = _find_detail(results, "mergeSha")
    if not commit_from or not commit_to:
        return step("failed", 0, "Commit-Bereich unbekannt: Schritt merge.main (baseSha, mergeSha) fehlt.")

    task_id = _find_detail(results, "taskId")
    event = build_release_deployed_event(
        trace_id=trace_id,
        release_id=release_id,
        environment="staging",
        commit_from=str(commit_from),
        commit_to=str(commit_to),
        image_digest=image_digest,
        merged_tasks=[str(task_id)] if task_id else [],
    )
    http_status, body = post_event(url, event, token=token, tenant_id=tenant_id)
    receipt = body if isinstance(body, dict) else None
    receipt_status = str((receipt or {}).get("status", "")).lower()
    accepted = (http_status == 201 and receipt_status == "accepted") or (
        http_status == 200 and receipt_status == "duplicate"
    )
    detail: Any = {
        "event": "release.deployed",
        "release_id": release_id,
        "environment": "staging",
        "commitRange": {"from": event["payload"]["commit_range"]["from"], "to": event["payload"]["commit_range"]["to"]},
        "imageDigest": image_digest,
    }
    if not accepted:
        detail = {**detail, "error": body}
    return step(
        "accepted" if accepted else "failed",
        http_status,
        detail,
        event_id=event["event_id"],
        receipt=receipt,
    )
