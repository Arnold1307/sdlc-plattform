"""Schritte 6–7: Merge im Demo-Repo und openwiki-Aktualisierung mit spec_ref."""

from __future__ import annotations

import json
import re
import subprocess
import uuid
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from steps.review import prepare_workdir, write_diff


def _run(cmd: list[str], *, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )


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


def merge_feature_to_main(workdir: Path) -> dict[str, str]:
    """Merged feature/passwd-reset nach main und gibt SHAs zurück."""
    base = _run(["git", "rev-parse", "main"], cwd=workdir)
    if base.returncode != 0:
        raise RuntimeError(f"git rev-parse main fehlgeschlagen: {base.stderr}")
    base_sha = base.stdout.strip()

    checkout = _run(["git", "checkout", "main"], cwd=workdir)
    if checkout.returncode != 0:
        raise RuntimeError(f"git checkout main fehlgeschlagen: {checkout.stderr}")

    merge = _run(
        ["git", "merge", "--no-ff", "-m", "Merge feature/passwd-reset (golden-path)", "feature/passwd-reset"],
        cwd=workdir,
    )
    if merge.returncode != 0:
        raise RuntimeError(f"git merge fehlgeschlagen: {merge.stderr or merge.stdout}")

    head = _run(["git", "rev-parse", "HEAD"], cwd=workdir)
    if head.returncode != 0:
        raise RuntimeError(f"git rev-parse HEAD fehlgeschlagen: {head.stderr}")
    return {"base_sha": base_sha, "merge_sha": head.stdout.strip()}


def _post_json(url: str, payload: dict, headers: dict[str, str], timeout: float = 30.0) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {"http_status": resp.status, "body": data}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Schritt 7 (openwiki) HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 7 (openwiki): nicht erreichbar ({exc})") from exc


def _get_json(url: str, headers: dict[str, str] | None = None, timeout: float = 15.0) -> dict:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return {"http_status": resp.status, "body": data}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"openwiki GET HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Schritt 7 (openwiki): nicht erreichbar ({exc})") from exc


def update_openwiki_page(
    *,
    openwiki_url: str,
    merge_sha: str,
    base_sha: str,
    spec_meta: dict[str, str],
    trace_id: str,
    project_path: str = "demo/passwd",
    page: str = "passwd-reset.md",
) -> dict:
    """POST /api/local/pages mit spec_ref und Prüfung per docs/file."""
    event_id = str(uuid.uuid4())
    headers = {
        "Content-Type": "application/json",
        "X-Requested-With": "openwiki-hub",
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
    created = _post_json(f"{openwiki_url.rstrip('/')}/api/local/pages", payload, headers)
    body = created["body"]
    project_id = body.get("projectId")
    if created["http_status"] not in (200, 201) or project_id is None:
        raise RuntimeError(f"openwiki local page upsert fehlgeschlagen: {body}")

    stored_ref = body.get("spec_ref") or {}
    if (
        stored_ref.get("ref") != spec_meta["ref"]
        or str(stored_ref.get("version")) != str(spec_meta["version"])
        or stored_ref.get("checksum") != spec_meta["checksum"]
    ):
        raise RuntimeError(f"spec_ref in Antwort weicht ab: {stored_ref}")

    # Baseline-Seite ohne Spec-Änderung anlegen, damit changedSince vergleichbar ist
    # (erster Lauf: Seite fehlte → changedSince true; zweiter Lauf mit gleicher Seite: false)

    query = urllib.parse.urlencode({"path": page})
    fetched = _get_json(
        f"{openwiki_url.rstrip('/')}/api/projects/{project_id}/docs/file?{query}",
        headers={"X-SDLC-Trace-Id": trace_id},
    )
    markdown = (fetched.get("body") or {}).get("markdown") or ""
    if "spec_ref:" not in markdown or spec_meta["ref"] not in markdown:
        raise RuntimeError("Seite enthält kein erwartetes spec_ref")
    if spec_meta["checksum"] not in markdown:
        raise RuntimeError("Seite enthält nicht die Spec-Checksum")

    return {
        "http_status": created["http_status"],
        "event_id": event_id,
        "project_id": project_id,
        "path": body.get("path"),
        "sha": body.get("sha"),
        "spec_ref": stored_ref,
        "changedSince": body.get("changedSince"),
        "receipt": {
            "status": "accepted",
            "projectId": project_id,
            "sha": body.get("sha"),
            "spec_ref": stored_ref,
        },
    }


def run_steps_6_to_7(
    root: Path,
    *,
    openwiki_url: str,
    trace_id: str,
    out_dir: Path,
    workdir: Path | None = None,
) -> dict:
    """Merge Demo-Feature und aktualisiert openwiki mit spec_ref."""
    from datetime import datetime, timezone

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
    wiki = update_openwiki_page(
        openwiki_url=openwiki_url,
        merge_sha=shas["merge_sha"],
        base_sha=shas["base_sha"],
        spec_meta=meta,
        trace_id=trace_id,
    )
    return {
        "base_sha": shas["base_sha"],
        "merge_sha": shas["merge_sha"],
        "spec_meta": meta,
        "wiki": wiki,
        "workdir": str(work),
    }
