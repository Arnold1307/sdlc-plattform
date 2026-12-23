"""Schritt 6: Merge des Demo-Features nach main.

Wird von steps/wiki.py (Schritte 6–7 mit company-brain) sowie einzeln über --step-6 genutzt.
"""

from __future__ import annotations

import subprocess
from datetime import datetime, timezone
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
        [
            "git", "-c", "user.name=Golden Path", "-c", "user.email=golden-path@example.invalid",
            "merge", "--no-ff", "-m", "Merge feature/passwd-reset (golden-path)", "feature/passwd-reset",
        ],
        cwd=workdir,
    )
    if merge.returncode != 0:
        raise RuntimeError(f"git merge fehlgeschlagen: {merge.stderr or merge.stdout}")

    head = _run(["git", "rev-parse", "HEAD"], cwd=workdir)
    if head.returncode != 0:
        raise RuntimeError(f"git rev-parse HEAD fehlgeschlagen: {head.stderr}")
    return {"base_sha": base_sha, "merge_sha": head.stdout.strip()}


def run_step_6(root: Path, *, out_dir: Path, workdir: Path | None = None) -> dict:
    """Bereitet das Demo-Repo vor und merged das Feature nach main."""
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    work = workdir or (out_dir / f"merge-workdir-{stamp}")
    if workdir is None:
        prepare_workdir(root, work)
        write_diff(work, out_dir / f"merge-{stamp}" / "pre-merge.diff")

    shas = merge_feature_to_main(work)
    return {"base_sha": shas["base_sha"], "merge_sha": shas["merge_sha"], "workdir": str(work)}
