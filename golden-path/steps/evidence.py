"""Schritt 8 (Nachweis, WS-06 T10): Nachweis pro Release bauen, abrufen und gegen AK-1 pruefen.

Nur Modus staging (GOLDEN_PATH_RELEASE_MODE=staging) ruft company-mcp auf:
1. POST /api/v1/evidence/releases/{releaseId}:build baut eine neue Revision.
2. GET  /api/v1/evidence/releases/{releaseId} liefert sdlc-evidence/v1 JSON.
Im Modus simulated wird nichts aufgerufen; das Protokoll vermerkt "übersprungen (simuliert)".

Anmeldung: Die Evidence-Endpunkte liegen unter /api/** und verlangen einen Bearer-PAT eines
Benutzers mit Rolle AUDITOR oder ADMIN (Bauen: ADMIN). Der Dienst-Token X-Company-Mcp-Token wird
dort nicht akzeptiert. Das PAT kommt aus GOLDEN_PATH_COMPANY_MCP_TOKEN und erscheint nie im Protokoll.

Nur Standardbibliothek.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any, Mapping
from urllib.parse import quote


EVIDENCE_TOKEN_ENV = "GOLDEN_PATH_COMPANY_MCP_TOKEN"
EVENTS_PATH_SUFFIX = "/api/v1/events"
EVIDENCE_PREFIX = "/api/v1/evidence/releases/"
SCHEMA_VERSION = "sdlc-evidence/v1"
SPEC_REF = "SPEC-GP-PASSWD"
AK1_CRITERIA = ("AK-1", "AK-2", "AK-3")
SKIPPED_DETAIL = "übersprungen (simuliert)"

# Lücken-Codes aus dem Nachweis-Builder, die einen AK-1-Punkt betreffen.
# Schlüssel: Lücken-Code, Wert: Schlüssel der direkten AK-1-Prüfung, die denselben Punkt abdeckt.
AK1_GAP_CODES = {
    "SPEC_WITHOUT_APPROVAL": "approvals",
    "MERGE_WITHOUT_REVIEW_REPORT": "report",
}


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _json_or_text(raw: bytes) -> Any:
    text = raw.decode("utf-8", errors="replace")
    try:
        return json.loads(text) if text else {}
    except json.JSONDecodeError:
        return text


def evidence_base_url(events_url: str) -> str | None:
    """Leitet die company-mcp-Basis-URL aus COMPANY_MCP_EVENTS_URL ab; None, wenn die Form nicht passt."""
    url = events_url.strip().rstrip("/")
    if not url.endswith(EVENTS_PATH_SUFFIX):
        return None
    return url[: -len(EVENTS_PATH_SUFFIX)]


def _request(method: str, url: str, *, token: str, timeout: float = 10.0) -> tuple[int, Any]:
    """Ruft company-mcp mit Bearer-PAT auf. Gibt (HTTP-Status, Antwort) zurück; 0 = keine Verbindung."""
    req = urllib.request.Request(
        url,
        data=b"" if method == "POST" else None,
        method=method,
        headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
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
        return 0, {"message": str(getattr(exc, "reason", exc))}


def _message(body: Any) -> str:
    if isinstance(body, dict) and body.get("message"):
        return str(body["message"])
    return str(body)


def _describe_failure(prefix: str, release_id: str, status: int, body: Any) -> str:
    if status == 0:
        return f"{prefix}: company-mcp nicht erreichbar ({_message(body)})"
    if status in (401, 403):
        return (
            f"{prefix}: Anmeldung abgelehnt (HTTP {status}): {_message(body)}. "
            f"Die Evidence-Endpunkte verlangen einen Bearer-PAT mit Rolle AUDITOR oder ADMIN "
            f"({EVIDENCE_TOKEN_ENV}), nicht den Dienst-Token."
        )
    if status == 404:
        return f"{prefix}: Kein Nachweis für Release {release_id} gefunden (HTTP 404): {_message(body)}"
    return f"{prefix}: HTTP {status}: {_message(body)}"


def _release_id(results: list[dict[str, Any]]) -> str | None:
    """Revisions-Kennung aus dem vorherigen Schritt release.deployed."""
    for step in reversed(results):
        detail = step.get("detail")
        if step.get("step") == "release.deployed" and isinstance(detail, dict) and detail.get("release_id"):
            return str(detail["release_id"])
    return None


def _has_cost(usage: Any) -> bool:
    value = usage.get("cost_eur") if isinstance(usage, dict) else None
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check_ak1(document: Mapping[str, Any]) -> tuple[list[str], list[dict[str, Any]]]:
    """Prueft AK-1 gegen einen sdlc-evidence/v1-Nachweis.

    Gibt (Verletzungen, Lücken) zurück. Jede Verletzung ist eine benannte Zeile. Eine Lücke
    ändert den Befund nur, wenn sie einen AK-1-Punkt betrifft; sonst wird sie nur ausgewiesen.
    """
    violations: list[str] = []
    raised: set[str] = set()

    def fail(key: str, text: str) -> None:
        if key not in raised:
            raised.add(key)
            violations.append(text)

    spec = next((s for s in document.get("specs") or [] if s.get("ref") == SPEC_REF), None)
    if spec is None:
        fail("spec", f"AK-1: Spec {SPEC_REF} fehlt im Nachweis")
    else:
        if not spec.get("approvals"):
            fail("approvals", f"AK-1: kein Freigebender (approvals) für {SPEC_REF}")
        present = {c.get("id") for c in spec.get("criteria") or []}
        for criterion_id in AK1_CRITERIA:
            if criterion_id not in present:
                fail(f"criterion:{criterion_id}", f"AK-1: Kriterium {criterion_id} fehlt in {SPEC_REF}")

    demo_changes = [c for c in document.get("changes") or [] if SPEC_REF in (c.get("spec_refs") or [])]
    if not demo_changes:
        fail("no_change", f"AK-1: kein Change zu {SPEC_REF} im Nachweis")
    else:
        if not any(c.get("review_report") for c in demo_changes):
            fail("report", f"AK-1: kein Prüfstand-Bericht (review_report) für {SPEC_REF}")
        if not any(c.get("review_feedback") for c in demo_changes):
            fail("feedback", f"AK-1: kein Review-Feedback (review_feedback) für {SPEC_REF}")

    if not any(_has_cost(usage) for usage in document.get("ai_usage") or []):
        fail("cost", "AK-1: kein llm.run mit Kosten (ai_usage mit cost_eur) im Nachweis")
    if not document.get("knowledge"):
        fail("knowledge", "AK-1: keine Wiki-Seite (knowledge, wiki.updated von company-brain) im Nachweis")

    demo_subjects = {
        f"{c.get('task_ref')} / {(c.get('merge') or {}).get('commit')}" for c in demo_changes
    }
    gaps_out: list[dict[str, Any]] = []
    for gap in document.get("gaps") or []:
        code = gap.get("code")
        subject = gap.get("subject")
        reason = gap.get("reason")
        relevant = (code == "SPEC_WITHOUT_APPROVAL" and subject == SPEC_REF) or (
            code == "MERGE_WITHOUT_REVIEW_REPORT" and subject in demo_subjects
        )
        if relevant and AK1_GAP_CODES[code] not in raised:
            fail(f"gap:{code}:{subject}", f"AK-1: Lücke {code} bei {subject}: {reason}")
        gaps_out.append({"code": code, "subject": subject, "reason": reason, "ak1": relevant})
    return violations, gaps_out


def run_evidence_step(
    environ: Mapping[str, str],
    *,
    mode: str,
    results: list[dict[str, Any]],
) -> dict[str, Any]:
    """Schritt 8 Nachweis: Build, Abruf und AK-1-Prüfung. Gibt den Protokollschritt zurück.

    Das PAT erscheint nie im Protokoll; Fehlkonfiguration bricht ab, bevor es einen Aufruf gibt.
    """
    started = time.perf_counter()

    def step(status: str, http_status: int | None, detail: Any) -> dict[str, Any]:
        return {
            "step": "evidence.ak1",
            "status": status,
            "http_status": http_status,
            "duration_ms": int((time.perf_counter() - started) * 1000),
            "detail": detail,
            "event_id": None,
            "receipt": None,
            "at": _now(),
        }

    if mode != "staging":
        return step("skipped", None, SKIPPED_DETAIL)

    token = (environ.get(EVIDENCE_TOKEN_ENV) or "").strip()
    if not token:
        return step("failed", 0, {"error": f"Konfiguration fehlt: {EVIDENCE_TOKEN_ENV}. Kein Aufruf ausgeführt."})

    events_url = (environ.get("COMPANY_MCP_EVENTS_URL") or "").strip()
    base = evidence_base_url(events_url) if events_url else None
    if base is None:
        return step(
            "failed",
            0,
            {"error": "COMPANY_MCP_EVENTS_URL muss auf /api/v1/events enden (daraus wird die Basis-URL abgeleitet). Kein Aufruf ausgeführt."},
        )

    release_id = _release_id(results)
    if not release_id:
        return step("failed", 0, {"error": "Release-Kennung unbekannt: release.deployed (release_id) fehlt."})

    url = f"{base}{EVIDENCE_PREFIX}{quote(release_id, safe='')}"
    build_status, build_body = _request("POST", f"{url}:build", token=token)
    if build_status != 201:
        return step(
            "failed",
            build_status,
            {"releaseId": release_id, "error": _describe_failure("Build", release_id, build_status, build_body)},
        )

    get_status, document = _request("GET", url, token=token)
    if get_status != 200:
        return step(
            "failed",
            get_status,
            {"releaseId": release_id, "error": _describe_failure("Abruf", release_id, get_status, document)},
        )
    if not isinstance(document, dict) or document.get("schema_version") != SCHEMA_VERSION:
        return step("failed", get_status, {"releaseId": release_id, "error": f"Antwort ist kein {SCHEMA_VERSION}-JSON."})

    violations, gaps = check_ak1(document)
    integrity = document.get("integrity") or {}
    detail = {
        "releaseId": release_id,
        "revision": (document.get("release") or {}).get("revision"),
        "documentStatus": document.get("status"),
        "hash": integrity.get("hash"),
        "ak1": "bestanden" if not violations else "nicht bestanden",
        "violations": violations,
        "gaps": gaps,
    }
    return step("accepted" if not violations else "failed", get_status, detail)
