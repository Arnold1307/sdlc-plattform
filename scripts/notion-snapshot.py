#!/usr/bin/env python3
"""Erzeugt einen datierten Stand-Snapshot für die Notion-Projektseiten.

Quellen (nur lesend, Standardbibliothek):
- Git-Zustand je Repo: repo_status.py des Skills notion-projektstatus (JSON)
- Versionen: Spring-Boot-Parent und Java-Release aus pom.xml, React/Angular/Vite
  aus package.json (erstes gefundenes Manifest je Repo)

Ausgabe (keine Commits, keine Notion-Schreibzugriffe):
- docs/snapshots/notion-stand-<datum>.json  (Rohdaten, maschinenlesbar)
- docs/snapshots/notion-stand-<datum>.md    (Übersicht zum Abgleich mit Notion)

Aufruf:
  python scripts/notion-snapshot.py [--roots C:/Develop/Projects C:/Develop/SDLC]
                                    [--out docs/snapshots] [--date 2026-12-20]

Die Notion-Callouts werden nicht automatisch geschrieben. Der Text entsteht aus
dem Snapshot und läuft danach durch check_callout.py des Skills.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_STATUS_SCRIPT = Path.home() / ".claude/skills/notion-projektstatus/scripts/repo_status.py"
DEFAULT_ROOTS = ["C:/Develop/Projects", "C:/Develop/SDLC"]
WATCHED_FRONTEND = ["react", "@angular/core", "vite", "typescript"]


def repo_status(status_script: Path, roots: list[str]) -> list[dict]:
    """Ruft repo_status.py im JSON-Modus auf und gibt die Repo-Liste zurück."""
    cmd = [sys.executable, str(status_script), *roots]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True, encoding="utf-8")
    return json.loads(out.stdout)


def find_root_of(name: str, roots: list[str]) -> Path | None:
    for root in roots:
        candidate = Path(root) / name
        if (candidate / ".git").exists():
            return candidate
    return None


def read_versions(repo: Path) -> dict:
    """Liest Java- und Framework-Versionen aus den ersten Manifesten im Repo."""
    result: dict = {}
    for pom in [repo / "pom.xml", repo / "backend" / "pom.xml"]:
        if pom.is_file():
            text = pom.read_text(encoding="utf-8", errors="replace")
            parent = re.search(
                r"<artifactId>spring-boot-starter-parent</artifactId>\s*<version>([^<]+)</version>",
                text,
            )
            java = re.search(r"<java\.version>([^<]+)</java\.version>", text) or re.search(
                r"<maven\.compiler\.release>([^<]+)</maven\.compiler\.release>", text
            )
            if parent:
                result["spring_boot"] = parent.group(1).strip()
            if java:
                result["java"] = java.group(1).strip()
            result["pom"] = str(pom.relative_to(repo)).replace("\\", "/")
            break
    for pkg in [repo / "frontend" / "package.json", repo / "package.json"]:
        if pkg.is_file():
            data = json.loads(pkg.read_text(encoding="utf-8"))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            picked = {k: deps[k] for k in WATCHED_FRONTEND if k in deps}
            if picked:
                result["frontend"] = picked
            result["package_json"] = str(pkg.relative_to(repo)).replace("\\", "/")
            break
    return result


def build_snapshot(status_script: Path, roots: list[str], today: str) -> dict:
    repos = []
    for entry in repo_status(status_script, roots):
        repo = find_root_of(entry["name"], roots)
        versions = read_versions(repo) if repo else {}
        repos.append({**entry, "versions": versions})
    not_clean = [r["name"] for r in repos if not r["clean"]]
    return {
        "datum": today,
        "quelle": "notion-snapshot.py + repo_status.py",
        "anzahl_repos": len(repos),
        "nicht_sauber": not_clean,
        "repos": repos,
    }


def render_markdown(snap: dict) -> str:
    lines = [
        f"# Notion-Stand-Snapshot {snap['datum']}",
        "",
        f"Repos: {snap['anzahl_repos']}, nicht sauber: {len(snap['nicht_sauber'])}.",
        "",
        "Diese Datei ist maschinell erzeugt. Zahlen in Notion nur aus dieser Datei übernehmen.",
        "",
        "| Repo | Branch | Stand | Zustand | Vorlauf/Rückstand | Spring Boot | Java |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in snap["repos"]:
        v = r.get("versions", {})
        zustand = "sauber" if r["clean"] else f"{r['changed']} geändert, {r['untracked']} neu"
        sync = f"+{r['ahead']} / -{r['behind']}" if r.get("has_upstream") else "kein Upstream"
        lines.append(
            f"| {r['name']} | {r['branch']} | {r['short_sha']} ({r['last_commit']}) | {zustand} | "
            f"{sync} | {v.get('spring_boot', '-')} | {v.get('java', '-')} |"
        )
    lines += ["", "Nicht sauber: " + (", ".join(snap["nicht_sauber"]) or "keine"), ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--roots", nargs="+", default=DEFAULT_ROOTS)
    parser.add_argument("--status-script", type=Path, default=DEFAULT_STATUS_SCRIPT)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "docs" / "snapshots")
    parser.add_argument("--date", default=dt.date.today().isoformat())
    args = parser.parse_args()

    snap = build_snapshot(args.status_script, args.roots, args.date)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / f"notion-stand-{args.date}.json").write_text(
        json.dumps(snap, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (args.out / f"notion-stand-{args.date}.md").write_text(render_markdown(snap), encoding="utf-8")
    print(f"Snapshot geschrieben: {args.out}/notion-stand-{args.date}.(json|md)")
    print(f"Repos: {snap['anzahl_repos']}, nicht sauber: {len(snap['nicht_sauber'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
