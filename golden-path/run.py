#!/usr/bin/env python3
"""Golden Path Ende-zu-Ende-Lauf (WS-05).

Nur Standardbibliothek. Schritte werden nach und nach ergaenzt.
Aktuell: Health-Pruefung, Trace-ID, Protokoll, --pause, Abbruch wenn ACTOR fehlt.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "out"


def _env(name: str, default: str) -> str:
    return os.environ.get(name, default).rstrip("/")


def _trace_id() -> str:
    return uuid.uuid4().hex


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _get_json(url: str, headers: dict[str, str] | None = None, timeout: float = 5.0) -> tuple[int, object]:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            data: object
            try:
                data = json.loads(body) if body else {}
            except json.JSONDecodeError:
                data = body
            return resp.status, data
    except urllib.error.HTTPError as exc:
        return exc.code, {"error": str(exc)}
    except urllib.error.URLError as exc:
        return 0, {"error": str(exc.reason if hasattr(exc, "reason") else exc)}


def step_health(name: str, url: str, trace_id: str) -> dict:
    started = time.perf_counter()
    status, payload = _get_json(
        url,
        headers={"traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01"},
    )
    ok = status == 200
    return {
        "step": name,
        "status": "accepted" if ok else "failed",
        "http_status": status,
        "duration_ms": int((time.perf_counter() - started) * 1000),
        "detail": payload if not ok else "ok",
        "event_id": None,
        "receipt": None,
        "at": _now(),
    }


def pause_if_requested(enabled: bool, label: str, url: str) -> None:
    if not enabled:
        return
    print(f"\n--pause: {label}")
    print(f"  URL: {url}")
    input("Enter fuer naechsten Schritt… ")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SDLC Golden Path Lauf")
    parser.add_argument("--pause", action="store_true", help="Nach jedem Schritt warten")
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Nur Health der Dienste pruefen (Zwischenstand vor vollen Schritten 1–8)",
    )
    parser.add_argument(
        "--import-demo",
        action="store_true",
        help="Nach Health: Demo-factory-spec direkt nach ACTOR importieren (ohne SpecLab-API)",
    )
    parser.add_argument(
        "--steps-1-2",
        action="store_true",
        help="SpecLab anlegen/freigeben/exportieren und ACTOR-Import (WS-05 T4)",
    )
    args = parser.parse_args(argv)

    speclab = _env("SPECLAB_URL", "http://localhost:8081")
    actor = _env("ACTOR_URL", "http://localhost:8082")
    openwiki = _env("OPENWIKI_URL", "http://localhost:8083")
    trace_id = _trace_id()
    run_id = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ") + "-" + trace_id[:8]

    results: list[dict] = []
    print(f"Golden Path Lauf {run_id}")
    print(f"trace_id={trace_id}")

    checks = [
        ("health.speclab", f"{speclab}/actuator/health", f"{speclab}"),
        ("health.actor", f"{actor}/actuator/health", f"{actor}"),
        ("health.openwiki", f"{openwiki}/healthz", f"{openwiki}"),
    ]
    if args.import_demo and not args.steps_1_2:
        checks = [c for c in checks if c[0] == "health.actor"]

    for name, health_url, ui_url in checks:
        pause_if_requested(args.pause, name, ui_url)
        result = step_health(name, health_url, trace_id)
        results.append(result)
        print(f"  {name}: {result['status']} (HTTP {result['http_status']})")
        if name == "health.actor" and result["status"] != "accepted":
            print("Schritt 2 (ACTOR): nicht erreichbar", file=sys.stderr)
            _write_out(run_id, trace_id, results)
            return 1
        if result["status"] != "accepted":
            print(f"{name}: Dienst nicht erreichbar", file=sys.stderr)
            _write_out(run_id, trace_id, results)
            return 1

    if args.check_only and not args.import_demo and not args.steps_1_2:
        _write_out(run_id, trace_id, results)
        print("Health-Check ok. Volle Schritte 1–8 folgen in T4+.")
        return 0

    markdown: str | None = None
    if args.steps_1_2:
        from steps.speclab import create_approve_export

        pause_if_requested(args.pause, "speclab.create_approve_export", speclab)
        started = time.perf_counter()
        try:
            exported = create_approve_export(
                speclab,
                admin_user=_env("SPECLAB_BOOTSTRAP_ADMIN_USERNAME", "gp-admin"),
                admin_password=_env("SPECLAB_BOOTSTRAP_ADMIN_PASSWORD", "golden-path-admin"),
                demo_password=_env("SPECLAB_GOLDEN_PATH_DEMO_PASSWORD", "golden-path-demo"),
                trace_id=trace_id,
            )
            markdown = exported["markdown"]
            results.append(
                {
                    "step": "speclab.create_approve_export",
                    "status": "accepted",
                    "http_status": 200,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "ticketKey": exported["ticket_key"],
                        "featureId": exported["feature_id"],
                        "specVersionId": exported["spec_version_id"],
                    },
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            print(f"  speclab.create_approve_export: accepted ({exported['ticket_key']})")
        except RuntimeError as exc:
            results.append(
                {
                    "step": "speclab.create_approve_export",
                    "status": "failed",
                    "http_status": 0,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": str(exc),
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            print(f"Schritt 1 (SpecLab): {exc}", file=sys.stderr)
            _write_out(run_id, trace_id, results)
            return 1

    if args.import_demo or args.steps_1_2:
        from steps.actor_import import import_factory_spec, load_demo_markdown

        pause_if_requested(args.pause, "actor.import", actor)
        started = time.perf_counter()
        try:
            body_md = markdown if markdown is not None else load_demo_markdown(ROOT)
            imported = import_factory_spec(
                actor,
                body_md,
                handoff_token=_env("ACTOR_HANDOFF_TOKEN", "golden-path-handoff-token"),
                team_id=_env("ACTOR_TEAM_ID", "b1000000-0000-0000-0000-000000000001"),
                trace_id=trace_id,
            )
            receipt = imported.get("receipt") or {}
            status = receipt.get("status") if isinstance(receipt, dict) else None
            status_norm = status.lower() if isinstance(status, str) else status
            ok = imported["http_status"] in (200, 201) and status_norm in (None, "accepted", "duplicate")
            step_name = "actor.import" if args.steps_1_2 else "actor.import_demo"
            results.append(
                {
                    "step": step_name,
                    "status": "accepted" if ok else "failed",
                    "http_status": imported["http_status"],
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "taskId": (imported.get("body") or {}).get("taskId"),
                        "subtaskCount": (imported.get("body") or {}).get("subtaskCount"),
                        "duplicate": (imported.get("body") or {}).get("duplicate"),
                    },
                    "event_id": imported.get("event_id"),
                    "receipt": receipt,
                    "at": _now(),
                }
            )
            print(f"  {step_name}: {'accepted' if ok else 'failed'}")
            _write_out(run_id, trace_id, results)
            return 0 if ok else 1
        except RuntimeError as exc:
            results.append(
                {
                    "step": "actor.import",
                    "status": "failed",
                    "http_status": 0,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": str(exc),
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            print(str(exc), file=sys.stderr)
            _write_out(run_id, trace_id, results)
            return 1

    results.append(
        {
            "step": "pending.steps_3_to_8",
            "status": "skipped",
            "http_status": None,
            "duration_ms": 0,
            "detail": "T4 mit --steps-1-2; T5–T7 folgen",
            "event_id": None,
            "receipt": None,
            "at": _now(),
        }
    )
    _write_out(run_id, trace_id, results)
    print("Health ok. Naechster Ausbau: python run.py --steps-1-2 (T4) bzw. T5 Review.")
    return 0


def _write_out(run_id: str, trace_id: str, results: list[dict]) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{run_id}-lauf.json"
    payload = {
        "run_id": run_id,
        "trace_id": trace_id,
        "finished_at": _now(),
        "steps": results,
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    latest = OUT_DIR / "latest-lauf.json"
    latest.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Protokoll: {path}")
    return path


if __name__ == "__main__":
    raise SystemExit(main())
