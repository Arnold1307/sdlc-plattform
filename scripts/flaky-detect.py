"""Erkennt flaky Tests aus JUnit-XML-Berichten mehrerer Läufe (WS-21 T8, A-7).

Ein Test ist flaky, wenn er in den Läufen einmal grün (passed) und einmal rot
(failed oder error) ist. Übersprungene Läufe (skipped) zählen nicht.
Der Aufrufer stellt sicher, dass alle Berichte vom selben Commit stammen; das
XML enthält den Commit nicht.

Aufruf:  python scripts/flaky-detect.py <bericht-oder-ordner> [...] [--out flaky.md]
Ein Ordner wird rekursiv nach *.xml durchsucht. Jede Datei ist ein Lauf.
Exit-Code 0 (auch bei Funden), 2 bei fehlenden oder ungültigen Berichten.
"""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

PASSED, FAILED, SKIPPED = "passed", "failed", "skipped"
RANK = {SKIPPED: 1, PASSED: 2, FAILED: 3}  # ein Lauf: rot schlägt grün schlägt übersprungen

TestKey = tuple[str, str]  # (classname, name)


@dataclass(frozen=True)
class Flaky:
    test: TestKey
    green: tuple[str, ...]
    red: tuple[str, ...]


def read_report(path: Path) -> dict[TestKey, str]:
    """Liest einen JUnit-Bericht. Wirft ValueError mit Dateiname bei ungültigem XML."""
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        raise ValueError(f"{path}: kein gültiges JUnit-XML ({exc})") from exc
    outcomes: dict[TestKey, str] = {}
    for case in root.iter("testcase"):
        key = (case.get("classname", ""), case.get("name", ""))
        tags = {child.tag for child in case}
        if tags & {"failure", "error"}:
            status = FAILED
        elif "skipped" in tags:
            status = SKIPPED
        else:
            status = PASSED
        previous = outcomes.get(key)
        if previous is None or RANK[status] > RANK[previous]:
            outcomes[key] = status
    return outcomes


def collect(inputs: list[Path]) -> dict[str, dict[TestKey, str]]:
    """Ordnet jedem Lauf sein Ergebnis zu. Bezeichnung: Dateiname bzw. Pfad relativ zum Ordner."""
    runs: dict[str, dict[TestKey, str]] = {}

    def add(label: str, path: Path) -> None:
        if label in runs:
            raise ValueError(f"doppelte Laufbezeichnung: {label}")
        runs[label] = read_report(path)

    for given in inputs:
        if given.is_dir():
            for path in sorted(given.rglob("*.xml")):
                add(f"{given.name}/{path.relative_to(given).as_posix()}", path)
        else:
            add(given.name, given)
    return runs


def find_flaky(runs: dict[str, dict[TestKey, str]]) -> list[Flaky]:
    seen: dict[TestKey, dict[str, list[str]]] = {}
    for label, outcomes in runs.items():
        for key, status in outcomes.items():
            if status in (PASSED, FAILED):
                seen.setdefault(key, {PASSED: [], FAILED: []})[status].append(label)
    return [
        Flaky(key, tuple(states[PASSED]), tuple(states[FAILED]))
        for key, states in sorted(seen.items())
        if states[PASSED] and states[FAILED]
    ]


def _display(key: TestKey) -> str:
    classname, name = key
    text = f"{classname}.{name}" if classname else name
    return text.replace("|", "\\|")


def render(flaky: list[Flaky], run_count: int) -> str:
    lines = [
        "# Flaky-Tests",
        "",
        f"Läufe: {run_count} (gleicher Commit vorausgesetzt, vom Aufrufer sicherzustellen)",
        f"Flaky: {len(flaky)}",
        "",
    ]
    if not flaky:
        lines.append("Keine flaky Tests gefunden.")
    else:
        lines += ["| Test | Grün in | Rot in |", "|---|---|---|"]
        for item in flaky:
            lines.append(
                f"| {_display(item.test)} | {', '.join(item.green)} | {', '.join(item.red)} |"
            )
    lines += [
        "",
        "Flaky-Tests zählen nicht als Beleg für ein kritisches Kriterium (WS-21 A-7).",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Flaky-Tests aus JUnit-XML-Läufen finden (WS-21 T8).")
    parser.add_argument("reports", nargs="+", type=Path, help="Berichtsdateien oder Ordner mit *.xml")
    parser.add_argument("--out", type=Path, default=Path("flaky.md"), help="Ausgabedatei (Standard: flaky.md)")
    args = parser.parse_args(argv)
    try:
        runs = collect(args.reports)
    except (OSError, ValueError) as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    if not runs:
        print("Fehler: keine JUnit-XML-Berichte gefunden.", file=sys.stderr)
        return 2
    args.out.write_text(render(find_flaky(runs), len(runs)), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
