"""Schritt 2: factory-spec/v1 nach ACTOR importieren (Zwischenstufe vor SpecLab-API)."""

from __future__ import annotations

import json
import uuid
import urllib.error
import urllib.request
from pathlib import Path


def import_factory_spec(
    actor_url: str,
    markdown: str,
    *,
    handoff_token: str,
    team_id: str,
    trace_id: str,
    event_id: str | None = None,
    timeout: float = 30.0,
) -> dict:
    """POST /api/v1/work/specs/import. Wirft RuntimeError bei HTTP-Fehler."""
    event_id = event_id or str(uuid.uuid4())
    body = json.dumps(
        {
            "teamId": team_id,
            "markdown": markdown,
            "priority": "MEDIUM",
            "column": "REQUIREMENT_ENGINEER",
        }
    ).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "X-Actor-Handoff-Token": handoff_token,
        "X-SDLC-Event-Id": event_id,
        "X-SDLC-Trace-Id": trace_id,
        "traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01",
    }
    req = urllib.request.Request(
        f"{actor_url.rstrip('/')}/api/v1/work/specs/import",
        data=body,
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            return {
                "http_status": resp.status,
                "event_id": event_id,
                "body": payload,
                "receipt": payload.get("receipt"),
            }
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"ACTOR Import HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 2 (ACTOR): nicht erreichbar ({exc})") from exc


def load_demo_markdown(root: Path) -> str:
    path = root / "demo" / "password-reset.factory-spec.md"
    return path.read_text(encoding="utf-8")
