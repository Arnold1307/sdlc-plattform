"""Erzeugt adr/REGISTER.md aus den ADR-Dateien (WS-20 A-4, T6).

Aufruf (Standardpfad ist relativ zum Skript, der Aufruf geht aus jedem Verzeichnis):
  python scripts/adr-register.py
  python scripts/adr-register.py --dir <ordner> [--dir <ordner> ...] [--output <datei>]

Gelesen werden Dateien ADR-NNN-*.md. Erwartete Kopfzeilen:
  # ADR-NNN: Titel
  Status: <Status> · TT.MM.JJJJ · ...
Fehlende Felder erscheinen als "fehlt" und erzeugen eine Warnung (stderr und Abschnitt
Hinweise im Register). Ein Fehler in einer Datei bricht den Lauf nicht ab.
Betroffene Specs: Verweise der Form specs/NN-name.md im Text des ADR.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DEFAULT_ADR_DIR = REPO_ROOT / "adr"
MISSING = "fehlt"

ADR_FILE = re.compile(r"^ADR-(\d+)-.*\.md$")
TITLE = re.compile(r"^#\s*ADR-\d+:\s*(.+?)\s*$")
STATUS = re.compile(r"^Status:\s*(.*?)\s*$")
DATE = re.compile(r"\b\d{2}\.\d{2}\.\d{4}\b")
SPEC_REF = re.compile(r"specs/\d+-[A-Za-z0-9._-]+\.md")


@dataclass(frozen=True)
class AdrEntry:
    adr_id: str
    number: int
    title: str
    status: str
    date: str
    specs: tuple
    file: Path


def _header_lines(lines: list[str]) -> list[str]:
    """Kopfbereich bis zur ersten Abschnittsüberschrift (## ...)."""
    header = []
    for line in lines:
        if line.startswith("## "):
            break
        header.append(line)
    return header


def parse_adr(path: Path) -> tuple[AdrEntry, list[str]]:
    match = ADR_FILE.match(path.name)
    if match is None:
        raise ValueError(f"kein ADR-Dateiname: {path.name}")
    number = int(match.group(1))
    adr_id = f"ADR-{match.group(1)}"
    text = path.read_text(encoding="utf-8")
    header = _header_lines(text.splitlines())
    warnings: list[str] = []

    title = MISSING
    for line in header:
        found = TITLE.match(line.strip())
        if found:
            title = found.group(1)
            break
    if title == MISSING:
        warnings.append(f"{adr_id} ({path.name}): Titelzeile '# ADR-NNN: Titel' fehlt")

    status, date = MISSING, MISSING
    for line in header:
        found = STATUS.match(line.strip())
        if found:
            parts = [p.strip() for p in found.group(1).split("·")]
            status = parts[0] or MISSING
            date_match = DATE.search(found.group(1))
            date = date_match.group(0) if date_match else MISSING
            break
    if status == MISSING:
        warnings.append(f"{adr_id} ({path.name}): Statuszeile 'Status: ...' fehlt")
    elif date == MISSING:
        warnings.append(f"{adr_id} ({path.name}): Datum (TT.MM.JJJJ) in der Statuszeile fehlt")

    specs = tuple(sorted(set(SPEC_REF.findall(text))))
    entry = AdrEntry(adr_id, number, title, status, date, specs, path)
    return entry, warnings


def collect(dirs: list[Path]) -> tuple[list[AdrEntry], list[str]]:
    entries: list[AdrEntry] = []
    warnings: list[str] = []
    for directory in dirs:
        if not directory.is_dir():
            warnings.append(f"Verzeichnis nicht gefunden, übersprungen: {directory}")
            continue
        for path in sorted(directory.glob("ADR-*.md")):
            if ADR_FILE.match(path.name) is None:
                warnings.append(f"Dateiname ohne ADR-Nummer übersprungen: {path.name}")
                continue
            entry, file_warnings = parse_adr(path)
            entries.append(entry)
            warnings.extend(file_warnings)
    entries.sort(key=lambda e: (e.number, str(e.file)))
    seen: dict[str, Path] = {}
    for entry in entries:
        if entry.adr_id in seen:
            warnings.append(
                f"{entry.adr_id}: doppelte ID in {seen[entry.adr_id].name} und {entry.file.name}"
            )
        else:
            seen[entry.adr_id] = entry.file
    return entries, warnings


def _display(path: Path) -> str:
    try:
        return path.resolve().relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return str(path)


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def render(entries: list[AdrEntry], warnings: list[str], sources=()) -> str:
    lines = [
        "# ADR-Register",
        "",
        "Automatisch erzeugt von `scripts/adr-register.py` (WS-20 T6, A-4). Nicht von Hand bearbeiten, "
        "sondern das Skript neu laufen lassen.",
        "",
        "## Aufruf",
        "",
        "    python scripts/adr-register.py                    # liest adr/ von sdlc-plattform",
        "    python scripts/adr-register.py --dir <ordner>     # weitere ADR-Ordner, mehrfach möglich",
        "    python scripts/adr-register.py --output <datei>   # Ziel, Standard adr/REGISTER.md",
        "",
        "Repos ohne ADR-Ordner erscheinen erst, wenn ihr Ordner per `--dir` angegeben wird. "
        "Fehlende Ordner stehen unter Hinweise.",
        "",
        "## Quellen",
        "",
    ]
    if sources:
        lines.extend(f"- `{_display(Path(s))}`" for s in sources)
    else:
        lines.append("- keine")
    lines += [
        "",
        "## ADRs",
        "",
        "| ID | Titel | Status | Datum | Betroffene Specs |",
        "|---|---|---|---|---|",
    ]
    for e in entries:
        specs = ", ".join(e.specs) if e.specs else "–"
        lines.append(f"| {e.adr_id} | {_cell(e.title)} | {_cell(e.status)} | {e.date} | {_cell(specs)} |")
    if not entries:
        lines.append("| – | keine ADR-Dateien gefunden | | | |")
    lines += ["", "## Hinweise", ""]
    if warnings:
        lines.extend(f"- {w}" for w in warnings)
    else:
        lines.append("- keine")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Erzeugt das ADR-Register (WS-20 T6).")
    parser.add_argument("--dir", action="append", type=Path, dest="dirs",
                        help="ADR-Ordner; mehrfach angeben. Standard: sdlc-plattform/adr")
    parser.add_argument("--output", type=Path, default=DEFAULT_ADR_DIR / "REGISTER.md",
                        help="Zieldatei. Standard: sdlc-plattform/adr/REGISTER.md")
    args = parser.parse_args(argv)

    dirs = args.dirs or [DEFAULT_ADR_DIR]
    entries, warnings = collect(dirs)
    text = render(entries, warnings, sources=dirs)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    for warning in warnings:
        print(f"WARNUNG: {warning}", file=sys.stderr)
    print(f"{len(entries)} ADR(s) geschrieben nach {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
