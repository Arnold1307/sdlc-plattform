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
    value = os.environ.get(name)
    if value is None:
        workspace = ROOT.parent.parent
        env_files = (ROOT / ".env", workspace / ".env.local", workspace / ".env")
        for env_file in env_files:
            if not env_file.is_file():
                continue
            for line in env_file.read_text(encoding="utf-8").splitlines():
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                key, separator, configured_value = line.partition("=")
                if separator and key.strip() == name:
                    value = configured_value.strip().strip("\"'")
                    break
            if value is not None:
                break
    return (value if value is not None else default).rstrip("/")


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
        headers={
            "traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01",
            "baggage": "sdlc.spec_ref=SPEC-GP-PASSWD@1",
        },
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


def _task_id_from_latest() -> str | None:
    latest = OUT_DIR / "latest-lauf.json"
    if not latest.is_file():
        return None
    try:
        payload = json.loads(latest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    for step in reversed(payload.get("steps") or []):
        detail = step.get("detail") or {}
        if isinstance(detail, dict) and detail.get("taskId"):
            return str(detail["taskId"])
    return None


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
    parser.add_argument(
        "--steps-3-5",
        action="store_true",
        help="Diff, pruefstand-scan/change/handoff und Review-Feedback (WS-05 T5)",
    )
    parser.add_argument(
        "--steps-6-7",
        action="store_true",
        help="Merge Demo-Repo nach main und company-brain-Aktualisierung mit spec_ref (WS-05 T6)",
    )
    parser.add_argument(
        "--step-6",
        action="store_true",
        help="Nur Merge im Demo-Repo nach main ohne company-brain (WS-05 T6)",
    )
    parser.add_argument(
        "--steps-8",
        action="store_true",
        help="release.deployed (simuliert, oder staging per GOLDEN_PATH_RELEASE_MODE), Nachweis-Pruefung AK-1 im Modus staging (WS-06 T10) und Protokoll-Validierung (WS-05 T7, WS-22 T5)",
    )
    parser.add_argument(
        "--check-trace",
        action="store_true",
        help="Nach dem Lauf Tempo nach Spans der Dienste fragen (WS-05 T9, Profil obs)",
    )
    parser.add_argument(
        "--task-id",
        help="ACTOR-Task-UUID fuer Schritte 3–5 (sonst Import, ACTOR_TASK_ID oder latest-lauf.json)",
    )
    args = parser.parse_args(argv)
    if not args.check_only and not any((
        args.import_demo, args.steps_1_2, args.steps_3_5, args.steps_6_7, args.step_6, args.steps_8,
    )):
        args.steps_1_2 = args.steps_3_5 = args.steps_6_7 = args.steps_8 = True

    speclab = _env("SPECLAB_URL", "http://localhost:8081")
    speclab_health = _env("SPECLAB_HEALTH_URL", "http://localhost:8085")
    actor = _env("ACTOR_URL", "http://localhost:8082")
    company_brain = _env("COMPANY_BRAIN_URL", "http://localhost:8083")
    tempo = _env("TEMPO_URL", "http://localhost:3200")
    handoff_token = _env("ACTOR_HANDOFF_TOKEN", "golden-path-handoff-token")
    brain_token = _env("COMPANY_BRAIN_SERVICE_TOKEN", "golden-path-brain-token")
    # Schritt 7 prüft beim Empfänger, ob wiki.updated angekommen ist (AK-1).
    mcp_events = _env("COMPANY_MCP_EVENTS_URL", "http://localhost:8084/api/v1/events")
    mcp_token = _env("COMPANY_MCP_SERVICE_TOKEN", "golden-path-mcp-token")
    mcp_tenant = _env("COMPANY_MCP_TENANT_ID", "a1a1a1a1-0000-4000-8000-000000000001")
    trace_id = _trace_id()
    run_id = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ") + "-" + trace_id[:8]

    results: list[dict] = []
    print(f"Golden Path Lauf {run_id}")
    print(f"trace_id={trace_id}")

    checks = [
        ("health.speclab", f"{speclab_health}/actuator/health/readiness", f"{speclab}"),
        ("health.actor", f"{actor}/actuator/health/readiness", f"{actor}"),
        ("health.company-brain", f"{company_brain}/actuator/health/readiness", f"{company_brain}"),
    ]
    only_actor = (args.import_demo or args.steps_3_5) and not args.check_trace
    only_wiki = (
        args.steps_6_7
        and not args.steps_1_2
        and not args.import_demo
        and not args.steps_3_5
        and not args.check_trace
    )
    only_merge = (
        args.step_6
        and not args.steps_6_7
        and not args.steps_1_2
        and not args.import_demo
        and not args.steps_3_5
        and not args.check_trace
    )
    if only_merge:
        # Der Merge laeuft lokal im Demo-Repo und braucht keinen Dienst.
        checks = []
    elif only_wiki:
        checks = [c for c in checks if c[0] == "health.company-brain"]
    elif only_actor and not args.steps_1_2 and not args.steps_6_7 and not args.step_6:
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

    if (
        args.check_only
        and not args.import_demo
        and not args.steps_1_2
        and not args.steps_3_5
        and not args.steps_6_7
        and not args.step_6
        and not args.steps_8
    ):
        _write_out(run_id, trace_id, results)
        print("Health-Check ok. Volle Schritte 1–8 folgen in T4+.")
        return 0

    markdown: str | None = None
    imported_task_id: str | None = None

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

    stamped_ref: str | None = None
    if args.import_demo or args.steps_1_2:
        from steps.actor_import import (
            import_factory_spec,
            load_demo_markdown,
            persist_stamped_markdown,
            stamp_factory_spec_ref,
        )

        pause_if_requested(args.pause, "actor.import", actor)
        started = time.perf_counter()
        try:
            body_md = markdown if markdown is not None else load_demo_markdown(ROOT)
            # T8 / A-6: eindeutige ref je Lauf (Zeitstempel-Suffix)
            stamp = run_id.replace(":", "").replace("-", "")[-16:]
            body_md = stamp_factory_spec_ref(body_md, stamp)
            persist_stamped_markdown(OUT_DIR, body_md)
            for line in body_md.splitlines():
                if line.startswith("ref:"):
                    stamped_ref = line.split(":", 1)[1].strip().strip("'\"")
                    break
            imported = import_factory_spec(
                actor,
                body_md,
                handoff_token=handoff_token,
                team_id=_env("ACTOR_TEAM_ID", "b1000000-0000-0000-0000-000000000001"),
                trace_id=trace_id,
            )
            receipt = imported.get("receipt") or {}
            status = receipt.get("status") if isinstance(receipt, dict) else None
            status_norm = status.lower() if isinstance(status, str) else status
            ok = imported["http_status"] in (200, 201) and status_norm in (None, "accepted", "duplicate")
            step_name = "actor.import" if args.steps_1_2 else "actor.import_demo"
            body = imported.get("body") or {}
            imported_task_id = body.get("taskId")
            results.append(
                {
                    "step": step_name,
                    "status": "accepted" if ok else "failed",
                    "http_status": imported["http_status"],
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "taskId": imported_task_id,
                        "subtaskCount": body.get("subtaskCount"),
                        "duplicate": body.get("duplicate"),
                        "specRef": stamped_ref,
                    },
                    "event_id": imported.get("event_id"),
                    "receipt": receipt,
                    "at": _now(),
                }
            )
            print(f"  {step_name}: {'accepted' if ok else 'failed'} (ref={stamped_ref})")
            if not ok:
                _write_out(run_id, trace_id, results)
                return 1
            if (
                not args.steps_3_5
                and not args.steps_6_7
                and not args.step_6
                and not args.steps_8
                and not args.check_trace
            ):
                _write_out(run_id, trace_id, results)
                return 0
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

    if args.steps_3_5:
        from steps.review import run_steps_3_to_5

        task_id = (
            args.task_id
            or imported_task_id
            or os.environ.get("ACTOR_TASK_ID")
            or _task_id_from_latest()
        )
        if not task_id:
            print(
                "Schritt 3–5: task_id fehlt (--task-id, ACTOR_TASK_ID, Import oder latest-lauf.json)",
                file=sys.stderr,
            )
            _write_out(run_id, trace_id, results)
            return 1

        pause_if_requested(args.pause, "review.diff_scan_change_handoff_feedback", actor)
        started = time.perf_counter()
        try:
            review = run_steps_3_to_5(
                ROOT,
                actor_url=actor,
                task_id=str(task_id),
                handoff_token=handoff_token,
                trace_id=trace_id,
                out_dir=OUT_DIR,
                brain_url=company_brain,
                brain_token=brain_token,
            )
            handoff = review.get("handoff") or {}
            delivery = handoff.get("delivery") or {}
            feedback = review.get("feedback") or {}
            feedback_body = feedback.get("body") or {}
            handoff_disp = (
                (delivery.get("response") or {}).get("disposition")
                if isinstance(delivery.get("response"), dict)
                else None
            )
            # deliver_handoff setzt status=delivered nur bei disposition=accepted
            handoff_ok = delivery.get("status") == "delivered"
            feedback_disp = feedback_body.get("disposition") or feedback_body.get("status")
            if isinstance(feedback_disp, str):
                feedback_disp = feedback_disp.lower()
            feedback_ok = feedback.get("http_status") in (200, 201) and feedback_disp in (
                None,
                "accepted",
                "duplicate",
            )
            ok = handoff_ok and feedback_ok
            results.append(
                {
                    "step": "review.diff_scan_change",
                    "status": "accepted",
                    "http_status": 200,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "taskId": task_id,
                        "commit": review.get("commit"),
                        "findings": review.get("findings"),
                        "artifacts": review.get("artifacts"),
                        "change_md": review.get("change_md"),
                    },
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            results.append(
                {
                    "step": "review.handoff",
                    "status": "accepted" if handoff_ok else "failed",
                    "http_status": delivery.get("status_code") or (200 if handoff_ok else 0),
                    "duration_ms": 0,
                    "detail": {
                        "taskId": task_id,
                        "deliveryStatus": delivery.get("status"),
                        "handoffId": handoff.get("handoff_id"),
                        "disposition": handoff_disp,
                    },
                    "event_id": None,
                    "receipt": delivery.get("response") if isinstance(delivery.get("response"), dict) else delivery,
                    "at": _now(),
                }
            )
            results.append(
                {
                    "step": "review.feedback",
                    "status": "accepted" if feedback_ok else "failed",
                    "http_status": feedback.get("http_status"),
                    "duration_ms": 0,
                    "detail": {
                        "taskId": task_id,
                        "disposition": feedback_disp,
                        "duplicate": feedback_body.get("duplicate"),
                    },
                    "event_id": feedback.get("event_id"),
                    "receipt": feedback_body,
                    "at": _now(),
                }
            )
            print(f"  review.diff_scan_change: accepted (findings={review.get('findings')})")
            brain_rev = review.get("brain_review")
            if isinstance(brain_rev, dict):
                decision = brain_rev.get("decision") or {}
                results.append(
                    {
                        "step": "review.company_brain",
                        "status": "accepted" if isinstance(decision.get("ok"), bool) else "failed",
                        "http_status": 200,
                        "duration_ms": 0,
                        "detail": {
                            "ok": decision.get("ok"),
                            "checked_specs": decision.get("checkedSpecs") or [],
                            "reasons": decision.get("reasons") or [],
                            "exit_code": brain_rev.get("exit_code"),
                        },
                        "event_id": None,
                        "receipt": None,
                        "at": _now(),
                    }
                )
                print(
                    "  review.company_brain: accepted "
                    f"(ok={decision.get('ok')}, checked_specs={len(decision.get('checkedSpecs') or [])})"
                )
            print(f"  review.handoff: {'accepted' if handoff_ok else 'failed'} ({delivery.get('status')})")
            print(f"  review.feedback: {'accepted' if feedback_ok else 'failed'} ({feedback_disp})")
            if not ok:
                _write_out(run_id, trace_id, results)
                return 1
            if not args.steps_6_7 and not args.step_6 and not args.steps_8 and not args.check_trace:
                _write_out(run_id, trace_id, results)
                return 0
        except RuntimeError as exc:
            results.append(
                {
                    "step": "review.steps_3_to_5",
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

    if args.steps_6_7:
        from functools import partial

        from steps.wiki import await_event_at_company_mcp, run_steps_6_to_7

        pause_if_requested(args.pause, "wiki.merge_and_company_brain", company_brain)
        started = time.perf_counter()
        try:
            wiki_result = run_steps_6_to_7(
                ROOT,
                company_brain_url=company_brain,
                service_token=brain_token,
                trace_id=trace_id,
                out_dir=OUT_DIR,
                verify_event=partial(await_event_at_company_mcp, mcp_events, mcp_token, mcp_tenant),
            )
            wiki = wiki_result.get("wiki") or {}
            spec_meta = wiki_result.get("spec_meta") or {}
            stored = wiki.get("spec_ref") or {}
            match = (
                stored.get("ref") == spec_meta.get("ref")
                and str(stored.get("version")) == str(spec_meta.get("version"))
                and stored.get("checksum") == spec_meta.get("checksum")
            )
            results.append(
                {
                    "step": "wiki.merge",
                    "status": "accepted",
                    "http_status": 200,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "baseSha": wiki_result.get("base_sha"),
                        "mergeSha": wiki_result.get("merge_sha"),
                        "workdir": wiki_result.get("workdir"),
                    },
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            results.append(
                {
                    "step": "wiki.company_brain_update",
                    "status": "accepted" if match else "failed",
                    "http_status": wiki.get("http_status"),
                    "duration_ms": 0,
                    "detail": {
                        "projectId": wiki.get("project_id"),
                        "path": wiki.get("path"),
                        "sha": wiki.get("sha"),
                        "changedSince": wiki.get("changedSince"),
                        "eventDelivery": wiki.get("eventDelivery"),
                        "spec_ref": stored,
                        "expected": spec_meta,
                    },
                    "event_id": wiki.get("event_id"),
                    "receipt": wiki.get("receipt"),
                    "at": _now(),
                }
            )
            print(f"  wiki.merge: accepted ({wiki_result.get('merge_sha')})")
            print(
                f"  wiki.company_brain_update: {'accepted' if match else 'failed'} "
                f"(changedSince={wiki.get('changedSince')})"
            )
            if not match:
                _write_out(run_id, trace_id, results)
                return 1
            if not args.steps_8 and not args.check_trace:
                _write_out(run_id, trace_id, results)
                return 0
            merge_sha_for_release = wiki_result.get("merge_sha")
        except RuntimeError as exc:
            results.append(
                {
                    "step": "wiki.steps_6_to_7",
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
    elif args.step_6:
        from steps.merge import run_step_6

        pause_if_requested(args.pause, "merge.main", actor)
        started = time.perf_counter()
        try:
            merged = run_step_6(ROOT, out_dir=OUT_DIR)
            results.append(
                {
                    "step": "merge.main",
                    "status": "accepted",
                    "http_status": 200,
                    "duration_ms": int((time.perf_counter() - started) * 1000),
                    "detail": {
                        "baseSha": merged.get("base_sha"),
                        "mergeSha": merged.get("merge_sha"),
                        "workdir": merged.get("workdir"),
                    },
                    "event_id": None,
                    "receipt": None,
                    "at": _now(),
                }
            )
            print(f"  merge.main: accepted ({merged.get('merge_sha')})")
            if not args.steps_8 and not args.check_trace:
                _write_out(run_id, trace_id, results)
                return 0
            merge_sha_for_release = merged.get("merge_sha")
        except RuntimeError as exc:
            results.append(
                {
                    "step": "merge.main",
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
    else:
        merge_sha_for_release = None

    if args.steps_8:
        from steps.protocol import (
            RELEASE_MODE_ENV,
            release_deployed_staging,
            release_mode,
            simulate_release_deployed,
        )

        pause_if_requested(args.pause, "release.deployed", actor)
        if merge_sha_for_release is None:
            for step in reversed(results):
                detail = step.get("detail") or {}
                if isinstance(detail, dict) and detail.get("mergeSha"):
                    merge_sha_for_release = detail["mergeSha"]
                    break
        try:
            mode = release_mode(os.environ)
        except ValueError as exc:
            print(f"Schritt 8 (release.deployed): {exc}", file=sys.stderr)
            _write_out(run_id, trace_id, results)
            return 1
        if mode == "staging":
            # WS-22 T5: echter Aufruf des Ereignis-Endpunkts gegen die lokale staging-Umgebung.
            step = release_deployed_staging(os.environ, trace_id=trace_id, results=results)
            results.append(step)
            print(f"  release.deployed: {step['status']}")
            if step["status"] != "accepted":
                _write_out(run_id, trace_id, results)
                return 1
        else:
            results.append(
                simulate_release_deployed(trace_id=trace_id, merge_sha=merge_sha_for_release)
            )
            print("  release.deployed: accepted (simulated)")
        if os.environ.get(RELEASE_MODE_ENV, "").strip():
            from steps.evidence import run_evidence_step

            evidence = run_evidence_step(os.environ, mode=mode, results=results)
            results.append(evidence)
            _print_evidence(evidence)
            if evidence["status"] == "failed":
                _write_out(run_id, trace_id, results)
                return 1
        if not args.check_trace:
            path = _write_out(run_id, trace_id, results, validate=True)
            return 0 if path is not None else 1

    if args.check_trace:
        # Mindestens Health der Dienste erzeugt Spans, wenn OTel aktiv ist.
        if not _append_trace_check(results, tempo_url=tempo, trace_id=trace_id):
            _write_out(run_id, trace_id, results)
            return 1
        path = _write_out(run_id, trace_id, results, validate=True)
        return 0 if path is not None else 1

    results.append(
        {
            "step": "pending.further",
            "status": "skipped",
            "http_status": None,
            "duration_ms": 0,
            "detail": "T9 mit --check-trace; T10 CI folgt",
            "event_id": None,
            "receipt": None,
            "at": _now(),
        }
    )
    _write_out(run_id, trace_id, results)
    print("Health ok. Naechster Ausbau: python run.py --check-trace (T9, Profil obs).")
    return 0


def _print_evidence(step: dict) -> None:
    detail = step.get("detail")
    if step["status"] == "skipped":
        print(f"  evidence.ak1: {detail}")
        return
    if not isinstance(detail, dict) or "error" in detail:
        error = detail.get("error") if isinstance(detail, dict) else detail
        print(f"  evidence.ak1: failed ({error})")
        return
    print(
        f"  evidence.ak1: {detail['ak1']} (Release {detail['releaseId']}, "
        f"Revision {detail['revision']}, Hash {detail['hash']})"
    )
    for gap in detail["gaps"]:
        tag = "AK-1" if gap["ak1"] else "ohne AK-1-Bezug"
        print(f"    Lücke {gap['code']} bei {gap['subject']}: {gap['reason']} [{tag}]")
    for violation in detail["violations"]:
        print(f"    - {violation}")


def _append_trace_check(results: list[dict], *, tempo_url: str, trace_id: str) -> bool:
    from steps.trace import check_trace

    started = time.perf_counter()
    checked = check_trace(tempo_url=tempo_url, trace_id=trace_id, require_pruefstand=True)
    ok = bool(checked.get("ok"))
    results.append(
        {
            "step": "trace.tempo",
            "status": "accepted" if ok else "failed",
            "http_status": 200 if ok else 404,
            "duration_ms": int((time.perf_counter() - started) * 1000),
            "detail": checked,
            "event_id": None,
            "receipt": {
                "status": "accepted" if ok else "rejected",
                "services": checked.get("matched"),
                "missing": checked.get("missing"),
            },
            "at": _now(),
        }
    )
    print(
        f"  trace.tempo: {'accepted' if ok else 'failed'} "
        f"(services={checked.get('found')}, missing={checked.get('missing')})"
    )
    return ok


def _write_out(
    run_id: str,
    trace_id: str,
    results: list[dict],
    *,
    validate: bool = False,
) -> Path | None:
    from steps.protocol import validate_lauf

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{run_id}-lauf.json"
    payload = {
        "run_id": run_id,
        "trace_id": trace_id,
        "finished_at": _now(),
        "steps": results,
    }
    if validate:
        errors = validate_lauf(payload)
        if errors:
            print("Protokoll-Schema verletzt:", file=sys.stderr)
            for err in errors:
                print(f"  - {err}", file=sys.stderr)
            path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            return None
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    latest = OUT_DIR / "latest-lauf.json"
    latest.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Protokoll: {path}")
    if validate:
        print("Protokoll: Schema ok")
    return path


if __name__ == "__main__":
    raise SystemExit(main())
