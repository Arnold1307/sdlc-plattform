"""Findet echte E-Mail-Adressen in Testdaten (WS-21 A-3, T5).

Erlaubt sind nur reservierte Beispiel-Domains (RFC 2606/6761): example.org, example.com,
example.net samt Subdomains sowie die TLDs .example, .invalid, .test und .localhost.

Aufruf:  python scripts/check-fixtures.py <pfad> [<pfad> ...]
Exit-Code 0 ohne Fund, 1 bei Fund (Ausgabe: datei:zeile: adresse).
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

TEXT_SUFFIXES = {".json", ".md", ".yaml", ".yml", ".sql", ".txt", ".csv", ".xml", ".properties", ".py", ".java", ".ts"}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
ALLOWED_DOMAINS = ("example.org", "example.com", "example.net")
ALLOWED_TLDS = ("example", "invalid", "test", "localhost")


@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    value: str


def is_allowed(domain: str) -> bool:
    domain = domain.lower()
    if any(domain == d or domain.endswith("." + d) for d in ALLOWED_DOMAINS):
        return True
    return domain.rsplit(".", 1)[-1] in ALLOWED_TLDS


def scan(roots: list[Path]) -> list[Finding]:
    findings: list[Finding] = []
    for root in roots:
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for path in files:
            if path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for number, line in enumerate(text.splitlines(), start=1):
                for match in EMAIL.finditer(line):
                    domain = match.group(1)
                    if domain.rsplit(".", 1)[-1].isdigit():
                        continue
                    if not is_allowed(domain):
                        findings.append(Finding(path, number, match.group(0)))
    return findings


def main(argv: list[str]) -> int:
    if not argv:
        print("Aufruf: check-fixtures.py <pfad> [<pfad> ...]", file=sys.stderr)
        return 2
    findings = scan([Path(a) for a in argv])
    for f in findings:
        print(f"{f.path}:{f.line}: {f.value}")
    if findings:
        print(f"{len(findings)} echte Adresse(n) in Testdaten gefunden.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
