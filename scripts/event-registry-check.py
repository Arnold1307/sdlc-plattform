"""Prüft das Ereignisregister docs/event-registry.md gegen Fixtures und Payload-Schemas.

Prüfungen:
- jeder Ereignistyp einer Fixture (valid und invalid) steht im Register;
- ein Register-Eintrag mit Status `umgesetzt lokal` hat eine Fixture;
- Fixture-Pfade existieren und tragen den Ereignistyp der Zeile;
- Payload-Schema ist `fehlt` oder verweist auf eine vorhandene Datei;
- Status ist einer der Werte `umgesetzt lokal`, `Entwurf`, `geplant`; Typen sind eindeutig.

Aufruf:  python scripts/event-registry-check.py [--register <datei>] [--root <wurzel>]
Standard: docs/event-registry.md in sdlc-plattform, Wurzel = Workspace (Ordner über sdlc-plattform).
Exit-Code 0 ohne Befund, 1 bei Befund, 2 bei Aufruf- oder Lesefehler.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PLATTFORM = SCRIPT_DIR.parent
DEFAULT_REGISTER = PLATTFORM / "docs" / "event-registry.md"
DEFAULT_ROOT = PLATTFORM.parent

HEADER = ["Typ", "Zweck", "Absender", "Empfänger", "Status", "Fixture", "Payload-Schema", "Quelle"]
STATUS_VALUES = ("umgesetzt lokal", "Entwurf", "geplant")
MISSING = "fehlt"
FIXTURE_DIRS = ("valid", "invalid")
FIXTURE_BASE = Path("sdlc-contracts") / "fixtures" / "events"
FIXTURE_CELL = re.compile(r"^`([^`]+)`$")
PAYLOAD_CELL = re.compile(r"^`([^`]+)`(?:\s*\(vorläufig\))?$")
SEPARATOR_CELL = re.compile(r"^:?-+:?$")


class RegisterError(Exception):
    """Register ist nicht lesbar oder hat keine gültige Tabelle."""


@dataclass(frozen=True)
class Row:
    line: int
    typ: str
    status: str
    fixture: str
    payload_schema: str


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_register(text: str) -> list[Row]:
    lines = text.splitlines()
    start = next(
        (i for i, line in enumerate(lines) if line.lstrip().startswith("|") and _cells(line)[:1] == ["Typ"]),
        None,
    )
    if start is None:
        raise RegisterError("keine Tabelle mit Kopfzeile 'Typ' gefunden")
    header = _cells(lines[start])
    if header != HEADER:
        raise RegisterError(f"Kopfzeile weicht ab: {' | '.join(header)}")

    rows: list[Row] = []
    for i in range(start + 2, len(lines)):
        if not lines[i].lstrip().startswith("|"):
            break
        cells = _cells(lines[i])
        if len(cells) != len(HEADER):
            raise RegisterError(f"Zeile {i + 1}: {len(cells)} statt {len(HEADER)} Spalten")
        rows.append(
            Row(
                line=i + 1,
                typ=cells[0].strip("`"),
                status=cells[4],
                fixture=cells[5],
                payload_schema=cells[6],
            )
        )
    return rows


def _read_event_type(path: Path) -> str | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None
    event_type = data.get("event_type") if isinstance(data, dict) else None
    return event_type if isinstance(event_type, str) else None


def _scan_fixtures(root: Path) -> tuple[dict[str, str | None], list[str]]:
    """Liefert {relativer Pfad: event_type} für alle Fixtures sowie Befunde zu unlesbaren Dateien."""
    found: dict[str, str | None] = {}
    errors: list[str] = []
    for kind in FIXTURE_DIRS:
        folder = root / FIXTURE_BASE / kind
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.json")):
            rel = path.relative_to(root).as_posix()
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                errors.append(f"{rel}: nicht lesbar ({exc.__class__.__name__})")
                continue
            event_type = data.get("event_type") if isinstance(data, dict) else None
            found[rel] = event_type if isinstance(event_type, str) else None
            if found[rel] is None:
                errors.append(f"{rel}: kein Feld event_type")
    return found, errors


def check(rows: list[Row], root: Path) -> list[str]:
    findings: list[str] = []
    registered: dict[str, Row] = {}
    for row in rows:
        where = f"Zeile {row.line} ({row.typ})"
        if row.typ in registered:
            findings.append(f"{where}: Ereignistyp doppelt (erste Zeile {registered[row.typ].line})")
        else:
            registered[row.typ] = row
        if row.status not in STATUS_VALUES:
            findings.append(f"{where}: Status '{row.status}' ungültig (erlaubt: {', '.join(STATUS_VALUES)})")

    fixtures, errors = _scan_fixtures(root)
    findings.extend(errors)
    for rel, event_type in fixtures.items():
        if event_type is not None and event_type not in registered:
            findings.append(f"{rel}: Ereignistyp '{event_type}' steht nicht im Register")

    for row in rows:
        findings.extend(_check_row(row, root))
    return findings


def _check_row(row: Row, root: Path) -> list[str]:
    where = f"Zeile {row.line} ({row.typ})"
    findings: list[str] = []

    if row.fixture == MISSING:
        if row.status == "umgesetzt lokal":
            findings.append(f"{where}: Status 'umgesetzt lokal' ohne Fixture")
    else:
        match = FIXTURE_CELL.match(row.fixture)
        if not match:
            findings.append(f"{where}: Fixture-Angabe ungültig: {row.fixture}")
        else:
            path = root / match.group(1)
            if not path.is_file():
                findings.append(f"{where}: Fixture-Datei fehlt: {match.group(1)}")
            else:
                event_type = _read_event_type(path)
                if event_type != row.typ:
                    findings.append(f"{where}: Fixture hat Ereignistyp '{event_type}'")

    if row.payload_schema != MISSING:
        match = PAYLOAD_CELL.match(row.payload_schema)
        if not match:
            findings.append(f"{where}: Payload-Schema-Angabe ungültig: {row.payload_schema}")
        elif not (root / match.group(1)).is_file():
            findings.append(f"{where}: Payload-Schema fehlt: {match.group(1)}")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prüft docs/event-registry.md gegen Fixtures und Payload-Schemas.")
    parser.add_argument("--register", type=Path, default=DEFAULT_REGISTER)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    args = parser.parse_args(argv)

    if not args.register.is_file():
        print(f"Register nicht gefunden: {args.register}", file=sys.stderr)
        return 2
    try:
        rows = parse_register(args.register.read_text(encoding="utf-8"))
    except (RegisterError, UnicodeDecodeError) as exc:
        print(f"Register nicht lesbar: {exc}", file=sys.stderr)
        return 2

    findings = check(rows, args.root)
    counts = Counter(row.status for row in rows)
    summary = ", ".join(f"{status}: {counts.get(status, 0)}" for status in STATUS_VALUES)
    for finding in findings:
        print(finding)
    if findings:
        print(f"{len(findings)} Befund(e) bei {len(rows)} Ereignistypen ({summary}).", file=sys.stderr)
        return 1
    print(f"OK: {len(rows)} Ereignistypen ({summary}), keine Befunde.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
