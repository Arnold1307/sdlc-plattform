"""Schritte 3–5: Diff, pruefstand-scan/change/handoff, menschliches Review-Feedback."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import uuid
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


PIPELINE_SRC = Path(__file__).resolve().parents[3] / "Pipeline" / "src"
CONTRACTS_SRC = Path(__file__).resolve().parents[3] / "sdlc-contracts" / "python" / "src"


def _pythonpath() -> str:
    parts = [str(PIPELINE_SRC), str(CONTRACTS_SRC)]
    existing = os.environ.get("PYTHONPATH", "")
    if existing:
        parts.append(existing)
    return os.pathsep.join(parts)


def _run(
    cmd: list[str],
    *,
    cwd: Path | None = None,
    extra_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = _pythonpath()
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )


def prepare_workdir(root: Path, workdir: Path) -> Path:
    """Klonnt das Demo-Bundle und holt main + feature/passwd-reset."""
    output_root = (root / "out").resolve()
    target = workdir.resolve()
    if target == output_root or not target.is_relative_to(output_root):
        raise RuntimeError(f"Arbeitsverzeichnis muss unter {output_root} liegen: {workdir}")
    bundle = root / "demo" / "demo-repo.bundle"
    if not bundle.is_file():
        raise RuntimeError(f"Demo-Bundle fehlt: {bundle}")
    if workdir.exists():
        shutil.rmtree(target)
    workdir.mkdir(parents=True, exist_ok=True)
    clone = _run(["git", "clone", str(bundle), str(workdir)])
    if clone.returncode != 0:
        raise RuntimeError(f"git clone Bundle fehlgeschlagen: {clone.stderr}")
    fetch = _run(["git", "fetch", "origin", "main:main"], cwd=workdir)
    if fetch.returncode != 0:
        raise RuntimeError(f"git fetch main fehlgeschlagen: {fetch.stderr}")
    checkout = _run(["git", "checkout", "feature/passwd-reset"], cwd=workdir)
    if checkout.returncode != 0:
        raise RuntimeError(f"git checkout feature fehlgeschlagen: {checkout.stderr}")
    return workdir


def write_diff(workdir: Path, diff_path: Path) -> str:
    """Schreibt UTF-8-Diff main...HEAD und gibt den HEAD-SHA zurück."""
    sha = _run(["git", "rev-parse", "HEAD"], cwd=workdir)
    if sha.returncode != 0:
        raise RuntimeError(f"git rev-parse fehlgeschlagen: {sha.stderr}")
    commit = sha.stdout.strip()
    diff = _run(["git", "diff", "main...HEAD"], cwd=workdir)
    if diff.returncode != 0:
        raise RuntimeError(f"git diff fehlgeschlagen: {diff.stderr}")
    diff_path.parent.mkdir(parents=True, exist_ok=True)
    diff_path.write_text(diff.stdout, encoding="utf-8")
    if "+++ b/" not in diff.stdout:
        raise RuntimeError("Diff enthält keine geänderten Dateien")
    return commit


def run_scan(diff_path: Path, report_path: Path, *, project: str, commit: str) -> dict:
    report_path.parent.mkdir(parents=True, exist_ok=True)
    proc = _run(
        [
            sys.executable,
            "-m",
            "pruefstand.scan_cli",
            str(diff_path),
            "--project",
            project,
            "--commit",
            commit,
            "--output",
            str(report_path),
        ]
    )
    if proc.returncode not in (0, 1):
        raise RuntimeError(f"pruefstand-scan fehlgeschlagen ({proc.returncode}): {proc.stderr}")
    return json.loads(report_path.read_text(encoding="utf-8"))


def run_change(
    *,
    diff_path: Path,
    scan_path: Path,
    spec_path: Path,
    tests_dir: Path,
    change_path: Path,
) -> Path:
    change_path.parent.mkdir(parents=True, exist_ok=True)
    proc = _run(
        [
            sys.executable,
            "-m",
            "pruefstand.change_cli",
            "--diff",
            str(diff_path),
            "--scan",
            str(scan_path),
            "--spec",
            str(spec_path),
            "--tests-dir",
            str(tests_dir),
            "--output",
            str(change_path),
        ]
    )
    if proc.returncode != 0:
        raise RuntimeError(f"pruefstand-change fehlgeschlagen ({proc.returncode}): {proc.stderr}")
    return change_path


def _otlp_base_endpoint(value: str) -> str:
    """OTEL_EXPORTER_OTLP_ENDPOINT ist eine Basis-URL; der OTLP-Exporter haengt /v1/traces selbst an."""
    base = value.strip().rstrip("/")
    if base.endswith("/v1/traces"):
        base = base[: -len("/v1/traces")]
    return base


def run_handoff(
    *,
    report_path: Path,
    handoff_path: Path,
    task_id: str,
    actor_url: str,
    token: str,
    commit: str,
    trace_id: str | None = None,
) -> dict:
    """pruefstand-handoff mit Delivery an ACTOR."""
    handoff_path.parent.mkdir(parents=True, exist_ok=True)
    deliver = f"{actor_url.rstrip('/')}/api/v1/work/agent-handoff"
    env = os.environ.copy()
    env["PYTHONPATH"] = _pythonpath()
    env["PRUEFSTAND_ACTOR_TOKEN"] = token
    if trace_id is not None:
        env["TRACEPARENT"] = f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01"
    # The runner executes on the host; Compose's collector DNS name is only
    # valid inside containers. Keep the host exporter independently configurable.
    env["OTEL_EXPORTER_OTLP_ENDPOINT"] = _otlp_base_endpoint(
        os.environ.get("PRUEFSTAND_OTLP_ENDPOINT", "http://localhost:4318")
    )
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "pruefstand.handoff_cli",
            str(report_path),
            "--output",
            str(handoff_path),
            "--task-id",
            task_id,
            "--deliver-url",
            deliver,
            "--expected-head-sha",
            commit,
        ],
        env=env,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Schritt 4 (Prüfstand Handoff): {proc.stderr or proc.stdout}")
    handoff = json.loads(handoff_path.read_text(encoding="utf-8"))
    delivery = handoff.get("delivery") or {}
    if delivery.get("status") not in ("delivered", "accepted", "prepared"):
        # deliver_handoff sets delivered on success
        status = delivery.get("status")
        if status != "delivered":
            raise RuntimeError(f"Handoff-Delivery Status unerwartet: {status} ({delivery})")
    return handoff


def post_human_feedback(
    *,
    actor_url: str,
    task_id: str,
    handoff: dict,
    token: str,
    trace_id: str,
    event_id: str | None = None,
) -> dict:
    """Menschliches Review: Befunde als dismissed/accepted an ACTOR review-feedback."""
    event_id = event_id or str(uuid.uuid4())
    report = dict(handoff.get("report") or {})
    findings = []
    for item in report.get("findings") or []:
        finding = dict(item)
        # Test-Passwort in Demo-Tests ist ein False Positive
        if finding.get("rule_id") == "credential-assignment":
            finding["status"] = "dismissed"
        elif finding.get("status") == "open":
            finding["status"] = "accepted"
        findings.append(finding)
    report["findings"] = findings

    material = {
        "task_id": task_id,
        "kind": "human-review",
        "report": report,
        "trace_id": trace_id,
    }
    handoff_id = hashlib.sha256(
        json.dumps(material, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()

    payload = {
        "handoff_version": 1,
        "handoff_id": handoff_id,
        "source": {
            "system": "golden-path",
            "project": report.get("project") or "demo-passwd",
            "commit_sha": report.get("commit_sha"),
            "task_id": task_id,
        },
        "report": report,
        "delivery": {
            "status": "prepared",
            "human_review_required": False,
        },
    }
    body = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "X-Actor-Handoff-Token": token,
        "X-SDLC-Event-Id": event_id,
        "X-SDLC-Trace-Id": trace_id,
        "traceparent": f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01",
    }
    url = f"{actor_url.rstrip('/')}/api/v1/work/tasks/{task_id}/review-feedback"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {"http_status": resp.status, "body": data, "event_id": event_id}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Schritt 5 (Review-Feedback) HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 5 (ACTOR): nicht erreichbar ({exc})") from exc


def run_brain_review(
    *,
    diff_path: Path,
    project: str,
    commit: str,
    brain_url: str,
    brain_token: str,
    out_path: Path,
    findings_path: Path,
    trace_id: str | None = None,
) -> dict:
    """Ruft pruefstand.brain_review gegen POST /api/reviews/merge-request auf."""
    cmd = [
        sys.executable,
        "-m",
        "pruefstand.brain_review",
        "--diff-file",
        str(diff_path),
        "--project",
        project,
        "--commit-sha",
        commit,
        "--brain-url",
        brain_url,
        "--output",
        str(out_path),
        "--findings-output",
        str(findings_path),
    ]
    parsed_scheme = urllib.parse.urlparse(brain_url)
    host = (parsed_scheme.hostname or "").lower()
    if parsed_scheme.scheme == "http" and host not in {"localhost", "127.0.0.1", "::1"}:
        cmd.append("--allow-insecure-http")
    extra_env = {
        "COMPANY_BRAIN_TOKEN": brain_token,
        "OTEL_EXPORTER_OTLP_ENDPOINT": _otlp_base_endpoint(
            os.environ.get("PRUEFSTAND_OTLP_ENDPOINT", "http://localhost:4318")
        ),
    }
    if trace_id:
        extra_env["TRACEPARENT"] = f"00-{trace_id}-{uuid.uuid4().hex[:16]}-01"
    proc = _run(cmd, extra_env=extra_env)
    if proc.returncode not in (0, 2):
        raise RuntimeError(f"pruefstand.brain_review fehlgeschlagen ({proc.returncode}): {proc.stderr}")
    try:
        decision = json.loads(out_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"pruefstand.brain_review Ausgabe unlesbar ({exc})") from exc
    return {
        "exit_code": proc.returncode,
        "decision": decision,
        "output_path": str(out_path),
        "findings_path": str(findings_path),
    }


def run_steps_3_to_5(
    root: Path,
    *,
    actor_url: str,
    task_id: str,
    handoff_token: str,
    trace_id: str,
    out_dir: Path,
    project: str = "demo-passwd",
    brain_url: str | None = None,
    brain_token: str | None = None,
) -> dict:
    """Führt Diff → scan → change → handoff → (optional company-brain review) → human feedback aus."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    work = out_dir / f"demo-workdir-{stamp}"
    artifacts = out_dir / f"review-{stamp}"
    artifacts.mkdir(parents=True, exist_ok=True)

    prepare_workdir(root, work)
    commit = write_diff(work, artifacts / "passwd.diff")
    report = run_scan(artifacts / "passwd.diff", artifacts / "scan.json", project=project, commit=commit)
    run_change(
        diff_path=artifacts / "passwd.diff",
        scan_path=artifacts / "scan.json",
        spec_path=root / "demo" / "password-reset.factory-spec.md",
        tests_dir=work / "tests",
        change_path=artifacts / "change.md",
    )
    brain_review = None
    if brain_url and brain_token:
        brain_review = run_brain_review(
            diff_path=artifacts / "passwd.diff",
            project=project,
            commit=commit,
            brain_url=brain_url,
            brain_token=brain_token,
            out_path=artifacts / "brain-review.json",
            findings_path=artifacts / "brain-findings.json",
            trace_id=trace_id,
        )
    handoff = run_handoff(
        report_path=artifacts / "scan.json",
        handoff_path=artifacts / "handoff.json",
        task_id=task_id,
        actor_url=actor_url,
        token=handoff_token,
        commit=commit,
        trace_id=trace_id,
    )
    feedback = post_human_feedback(
        actor_url=actor_url,
        task_id=task_id,
        handoff=handoff,
        token=handoff_token,
        trace_id=trace_id,
    )
    return {
        "commit": commit,
        "findings": len(report.get("findings") or []),
        "artifacts": str(artifacts),
        "brain_review": brain_review,
        "handoff": handoff,
        "feedback": feedback,
        "change_md": str(artifacts / "change.md"),
    }
