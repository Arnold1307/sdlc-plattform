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


def stamp_factory_spec_ref(markdown: str, suffix: str) -> str:
    """Haengt einen Zeitstempel-Suffix an die Frontmatter-ref (A-6 / T8)."""
    import re

    clean = suffix.strip().replace(" ", "")
    if not clean:
        raise ValueError("suffix must not be empty")

    def repl(match: re.Match[str]) -> str:
        prefix = match.group(1)
        open_q = match.group(2) or ""
        current = match.group(3)
        close_q = match.group(4) or open_q
        # Idempotent: vorhandenen -gp- Suffix ersetzen
        base = re.sub(r"-gp-[0-9a-zA-Z]+$", "", current)
        return f"{prefix}{open_q}{base}-gp-{clean}{close_q}"

    updated, count = re.subn(
        r"^(ref:\s*)(['\"]?)([^'\"\n]+)(['\"]?)\s*$",
        repl,
        markdown,
        count=1,
        flags=re.MULTILINE,
    )
    if count != 1:
        raise RuntimeError("factory-spec Frontmatter ref nicht gefunden")
    return updated


def persist_stamped_markdown(out_dir: Path, markdown: str) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "latest-factory-spec.md"
    path.write_text(markdown, encoding="utf-8")
    return path
