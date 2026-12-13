"""Schritte 6–7: Merge im Demo-Repo und company-brain-Aktualisierung mit spec_ref."""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path

from steps.merge import merge_feature_to_main
from steps.review import prepare_workdir, write_diff


def parse_factory_spec_meta(markdown: str) -> dict[str, str]:
    """Liest ref/version/checksum aus factory-spec Frontmatter."""
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", markdown)
    if not match:
        raise RuntimeError("factory-spec Frontmatter fehlt")
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("'\"")
        if key in ("ref", "version", "checksum", "title"):
            meta[key] = value
    for required in ("ref", "version", "checksum"):
        if required not in meta or not meta[required]:
            raise RuntimeError(f"factory-spec Frontmatter ohne {required}")
    return meta


def _post_json(url: str, payload: dict, headers: dict[str, str], timeout: float = 30.0) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {"http_status": resp.status, "body": data}
    except urllib.error.HTTPError as exc:
        with exc:
            detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Schritt 7 (company-brain) HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 7 (company-brain): nicht erreichbar ({exc})") from exc


def _get_json(url: str, headers: dict[str, str] | None = None, timeout: float = 15.0) -> dict:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {"http_status": resp.status, "body": data}
    except urllib.error.HTTPError as exc:
        with exc:
            detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"company-brain GET HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 7 (company-brain): nicht erreichbar ({exc})") from exc


def _get_status(url: str, headers: dict[str, str], timeout: float = 10.0) -> tuple[int, dict] | None:
    """GET ohne Ausnahme bei HTTP-Fehlern. None, wenn der Dienst nicht antwortet (dann wird erneut gefragt)."""
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8") or "{}"
            return resp.status, json.loads(raw)
    except urllib.error.HTTPError as exc:
        with exc:
            exc.read()
        return exc.code, {}
    except (urllib.error.URLError, TimeoutError, ConnectionError):
        return None


def await_event_at_company_mcp(
    events_url: str,
    service_token: str,
    tenant_id: str,
    event_id: str,
    *,
    timeout_s: float = 60.0,
    interval_s: float = 2.0,
    fetch: Callable[[str, dict[str, str]], tuple[int, dict] | None] = _get_status,
    sleep: Callable[[float], None] = time.sleep,
    monotonic: Callable[[], float] = time.monotonic,
) -> dict:
    """Wartet, bis company-mcp das Ereignis gespeichert hat (AK-1, WS-25 A-4).

    company-brain stellt wiki.updated über die Outbox zu. Erst wenn company-mcp die event_id unter
    diesem Mandanten liefert, gilt die Zustellung als belegt. Scheitert das innerhalb der Frist, bricht
    Schritt 7 ab.
    """
    url = f"{events_url.rstrip('/')}/{event_id}"
    headers = {"X-Company-Mcp-Token": service_token, "X-SDLC-Tenant-Id": tenant_id}
    deadline = monotonic() + timeout_s
    last = "keine Antwort"
    while True:
        result = fetch(url, headers)
        if result is not None:
            status, body = result
            if status == 200 and body.get("event_id") == event_id:
                return body
            last = f"HTTP {status}"
        if monotonic() >= deadline:
            raise RuntimeError(
                f"wiki.updated {event_id} ist nach {timeout_s:.0f}s nicht bei company-mcp angekommen ({last}). "
                "Outbox von company-brain und Erreichbarkeit von company-mcp prüfen."
            )
        sleep(interval_s)


def update_company_brain_page(
    *,
    company_brain_url: str,
    service_token: str,
    merge_sha: str,
    base_sha: str,
    spec_meta: dict[str, str],
    trace_id: str,
    project_path: str = "demo/passwd",
    page: str = "passwd-reset.md",
    verify_event: Callable[[str], dict] | None = None,
) -> dict:
    """POST /api/local/pages mit spec_ref und Prüfung per GET /api/local/pages?ref=…"""
    event_id = str(uuid.uuid4())
    headers = {
        "Content-Type": "application/json",
        "X-Company-Brain-Token": service_token,
        "X-SDLC-Event-Id": event_id,
        "X-SDLC-Trace-Id": trace_id,
        "traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01",
    }
    payload = {
        "projectPath": project_path,
        "page": page,
        "sha": merge_sha,
        "title": spec_meta.get("title") or "Passwort zurücksetzen",
        "body": (
            "# Passwort zurücksetzen\n\n"
            "Dokumentation der Demo-Umsetzung nach Merge in `main`.\n\n"
            f"Commit: `{merge_sha}`\n"
        ),
        "spec_ref": {
            "ref": spec_meta["ref"],
            "version": spec_meta["version"],
            "checksum": spec_meta["checksum"],
        },
        "changedSince": base_sha,
    }
    base_url = company_brain_url.rstrip("/")
    created = _post_json(f"{base_url}/api/local/pages", payload, headers)
    body = created["body"]
    project_id = body.get("projectId")
    if created["http_status"] not in (200, 201) or project_id is None:
        raise RuntimeError(f"company-brain local page upsert fehlgeschlagen: {body}")

    stored_ref = body.get("spec_ref") or {}
    if (
        stored_ref.get("ref") != spec_meta["ref"]
        or str(stored_ref.get("version")) != str(spec_meta["version"])
        or stored_ref.get("checksum") != spec_meta["checksum"]
    ):
        raise RuntimeError(f"spec_ref in Antwort weicht ab: {stored_ref}")

    # Ohne Zustellung fehlt wiki.updated im Nachweis (AK-1). Dann ist Schritt 7 nicht bestanden,
    # auch wenn die Seite selbst gespeichert wurde.
    # company-brain reiht das Ereignis nur ein ("queued"). Bestanden ist Schritt 7 erst, wenn company-mcp
    # die event_id tatsächlich gespeichert hat (verify_event). Ohne Prüfung gilt er als nicht bestanden.
    delivery = body.get("eventDelivery")
    if delivery != "queued":
        raise RuntimeError(
            f"wiki.updated nicht eingereiht (eventDelivery={delivery!r}); "
            "Schritt 7 gilt nicht als bestanden. Dienst-Konfiguration von company-brain prüfen."
        )
    if verify_event is None:
        raise RuntimeError("wiki.updated nicht geprüft: keine company-mcp-Prüfung konfiguriert.")
    verified = verify_event(event_id)

    wiki_ref = f"{project_path}/wiki/{page}@{merge_sha}"
    query = urllib.parse.urlencode({"ref": wiki_ref, "since": base_sha})
    fetched = _get_json(
        f"{base_url}/api/local/pages?{query}",
        headers={
            "X-Company-Brain-Token": service_token,
            "X-SDLC-Trace-Id": trace_id,
            "traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01",
        },
    )
    resolved = fetched.get("body") or {}
    markdown = resolved.get("markdown") or ""
    if "spec_ref:" not in markdown or spec_meta["ref"] not in markdown:
        raise RuntimeError("Seite enthält kein erwartetes spec_ref")
    if spec_meta["checksum"] not in markdown:
        raise RuntimeError("Seite enthält nicht die Spec-Checksum")

    receipt = body.get("receipt") or {
        "eventId": event_id,
        "receiver": "company-brain",
        "status": "accepted",
        "projectId": project_id,
        "sha": body.get("sha"),
        "spec_ref": stored_ref,
    }
    return {
        "http_status": created["http_status"],
        "event_id": event_id,
        "project_id": project_id,
        "path": body.get("path"),
        "sha": body.get("sha"),
        "spec_ref": stored_ref,
        "changedSince": body.get("changedSince"),
        "eventDelivery": body.get("eventDelivery"),
        "receipt": receipt,
        "event_at_company_mcp": verified,
    }


def run_steps_6_to_7(
    root: Path,
    *,
    company_brain_url: str,
    service_token: str,
    trace_id: str,
    out_dir: Path,
    workdir: Path | None = None,
    verify_event: Callable[[str], dict] | None = None,
) -> dict:
    """Merge Demo-Feature und aktualisiert company-brain mit spec_ref."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    work = workdir or (out_dir / f"wiki-workdir-{stamp}")
    if workdir is None:
        prepare_workdir(root, work)
        write_diff(work, out_dir / f"wiki-{stamp}" / "pre-merge.diff")

    shas = merge_feature_to_main(work)
    stamped = out_dir / "latest-factory-spec.md"
    spec_path = stamped if stamped.is_file() else (root / "demo" / "password-reset.factory-spec.md")
    spec_md = spec_path.read_text(encoding="utf-8")
    meta = parse_factory_spec_meta(spec_md)
    wiki = update_company_brain_page(
        company_brain_url=company_brain_url,
        service_token=service_token,
        merge_sha=shas["merge_sha"],
        base_sha=shas["base_sha"],
        spec_meta=meta,
        trace_id=trace_id,
        verify_event=verify_event,
    )
    return {
        "base_sha": shas["base_sha"],
        "merge_sha": shas["merge_sha"],
        "spec_meta": meta,
        "wiki": wiki,
        "workdir": str(work),
    }
