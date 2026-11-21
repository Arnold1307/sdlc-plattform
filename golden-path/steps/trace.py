"""T9: Trace-Prüfung gegen Tempo (Profil obs)."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


# Erwartete service.name-Werte in Tempo (exakte Aliase, case-insensitive).
EXPECTED_SERVICES = (
    ("speclab", ("speclab",)),
    ("actor", ("actor",)),
    ("company-brain", ("company-brain", "open-brain")),
    ("pruefstand", ("pruefstand", "pipeline")),
)


def _get_json(url: str, timeout: float = 15.0) -> tuple[int, Any]:
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            try:
                data = json.loads(body) if body else {}
            except json.JSONDecodeError:
                data = body
            return resp.status, data
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        return exc.code, {"error": detail}
    except urllib.error.URLError as exc:
        return 0, {"error": str(exc.reason if hasattr(exc, "reason") else exc)}


def fetch_trace(tempo_url: str, trace_id: str) -> dict[str, Any]:
    """Holt einen Trace von Tempo (GET /api/traces/{traceId})."""
    tid = trace_id.strip().lower().replace("-", "")
    if len(tid) != 32 or any(c not in "0123456789abcdef" for c in tid):
        raise RuntimeError(f"trace_id ungueltig: {trace_id!r}")
    base = tempo_url.rstrip("/")
    status, payload = _get_json(f"{base}/api/traces/{tid}")
    if status == 404:
        # Fallback: Search-Tag
        query = urllib.parse.urlencode({"tags": f"trace_id={tid}", "limit": 20})
        status2, search = _get_json(f"{base}/api/search?{query}")
        if status2 != 200:
            raise RuntimeError(f"Tempo search HTTP {status2}: {search}")
        traces = (search or {}).get("traces") if isinstance(search, dict) else None
        if not traces:
            raise RuntimeError(f"Tempo: kein Trace fuer {tid}")
        # Search liefert oft nur Metadaten; Detail erneut laden
        status, payload = _get_json(f"{base}/api/traces/{tid}")
        if status != 200:
            return {"trace_id": tid, "search": search, "detail_status": status}
    elif status != 200:
        raise RuntimeError(f"Tempo GET trace HTTP {status}: {payload}")
    return payload if isinstance(payload, dict) else {"raw": payload}


def collect_service_names(trace_payload: dict[str, Any]) -> set[str]:
    """Sammelt service.name aus Tempo-Batches / Spans."""
    names: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            # resource.attributes
            resource = node.get("resource")
            if isinstance(resource, dict):
                attrs = resource.get("attributes") or []
                if isinstance(attrs, list):
                    for attr in attrs:
                        if not isinstance(attr, dict):
                            continue
                        key = attr.get("key") or attr.get("Key")
                        if key in ("service.name", "service_name"):
                            val = attr.get("value") or attr.get("Value") or {}
                            if isinstance(val, dict):
                                s = val.get("stringValue") or val.get("Value.string_value") or val.get("string_value")
                                if s:
                                    names.add(str(s))
                            elif isinstance(val, str):
                                names.add(val)
                attrs_map = resource.get("attributesMap") or resource.get("attrs")
                if isinstance(attrs_map, dict) and "service.name" in attrs_map:
                    names.add(str(attrs_map["service.name"]))
            processes = node.get("processes")
            if isinstance(processes, dict):
                for proc in processes.values():
                    if isinstance(proc, dict) and proc.get("serviceName"):
                        names.add(str(proc["serviceName"]))
                    elif isinstance(proc, dict):
                        walk(proc)
            batches = node.get("batches")
            if isinstance(batches, list):
                for batch in batches:
                    walk(batch)
            for key in ("resourceSpans", "scopeSpans", "spans", "spanSet", "spanSets"):
                if key in node:
                    walk(node[key])
            for value in node.values():
                if isinstance(value, (dict, list)):
                    walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(trace_payload)
    return names


def match_expected_services(found: set[str]) -> dict[str, Any]:
    lowered = {name.lower() for name in found}
    matched: dict[str, str | None] = {}
    missing: list[str] = []
    for label, aliases in EXPECTED_SERVICES:
        hit = None
        for alias in aliases:
            for name in lowered:
                if alias == name:
                    hit = name
                    break
            if hit:
                break
        matched[label] = hit
        if hit is None:
            missing.append(label)
    return {
        "found": sorted(found),
        "matched": matched,
        "missing": missing,
        "ok": len(missing) == 0,
    }


def check_trace(
    *,
    tempo_url: str,
    trace_id: str,
    require_pruefstand: bool = False,
    attempts: int = 6,
    delay_seconds: float = 5.0,
) -> dict[str, Any]:
    """Prüft, ob Tempo Spans der Golden-Path-Dienste für trace_id hat.

    Prüfstand läuft oft lokal ohne OTel-Export; standardmäßig optional.
    """
    import time

    last_error: str | None = None
    result: dict[str, Any] = {
        "found": [],
        "matched": {},
        "missing": ["speclab", "actor", "company-brain"],
        "ok": False,
    }
    for attempt in range(1, attempts + 1):
        try:
            payload = fetch_trace(tempo_url, trace_id)
            found = collect_service_names(payload)
            result = match_expected_services(found)
            if not require_pruefstand and "pruefstand" in result["missing"]:
                result["missing"] = [m for m in result["missing"] if m != "pruefstand"]
                result["ok"] = len(result["missing"]) == 0
                result["pruefstand_optional"] = True
            result["trace_id"] = trace_id.strip().lower().replace("-", "")
            result["span_services"] = result["found"]
            result["attempts"] = attempt
            if result["ok"]:
                return result
            last_error = f"missing={result['missing']} found={result['found']}"
        except RuntimeError as exc:
            last_error = str(exc)
            result = {
                "found": [],
                "matched": {},
                "missing": ["speclab", "actor", "company-brain"]
                + (["pruefstand"] if require_pruefstand else []),
                "ok": False,
                "error": last_error,
                "trace_id": trace_id.strip().lower().replace("-", ""),
                "attempts": attempt,
            }
        if attempt < attempts:
            time.sleep(delay_seconds)
    if last_error and "error" not in result:
        result["error"] = last_error
    return result
