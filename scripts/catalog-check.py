"""Prueft catalog.yaml, den zentralen Dienstkatalog (PROJEKTUEBERSICHT 7.2).

Aufruf (aus sdlc-plattform):
    python scripts/catalog-check.py [pfad/zur/catalog.yaml]

Ohne Argument wird sdlc-plattform/catalog.yaml geprueft. Bezugsordner fuer die
Projektordner und die Ereignisfixtures ist der Elternordner des Katalogs (der Workspace).

Parser: eigener enger YAML-Parser, ohne PyYAML und ohne Node. Unterstuetzt werden
Mappings (Einrueckung mit Leerzeichen), Listen aus Skalaren ("- wert", eingerueckt),
Skalare (plain oder gequotet), '#'-Kommentare und '[]' als leere Liste. Anker,
Flow-Syntax, Listen aus Mappings und Mehrzeilenstrings fuehren zu einem Fehler.
Warum eigener Parser: observability/scripts/slo_yaml.py kann keine Listen; js-yaml
aus SpecLab waere eine zweite Laufzeit mit festem Pfad.

Ergebnis: Fehler machen den Lauf rot. Offene Punkte (owner 'zu benennen', repo_remote
'unbekannt') sind Hinweise und kein Fehler.
Exit-Code: 0 ohne Fehler, 1 bei Fehlern, 2 bei Aufruffehlern.
"""
from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROLLEN = ["liefern", "wissen", "regel-modell", "befaehigung", "klammer"]
STATUS = ["aktiv", "entwurf", "lokal", "archiviert"]
PFLICHT = [
    "name", "ordner", "rolle_in_kette", "stack", "repo_remote", "vertraege",
    "produziert_ereignisse", "konsumiert_ereignisse", "owner", "status",
    "slo", "runbook", "dashboard",
]
LISTEN = ["stack", "vertraege", "produziert_ereignisse", "konsumiert_ereignisse"]
PFADE = ["slo", "runbook", "dashboard"]
PLATZHALTER_OWNER = "zu benennen"
UNBEKANNT = "unbekannt"
VERTRAG = re.compile(r"^[a-z0-9-]+/v\d+$")
FIXTURES = Path("sdlc-contracts") / "fixtures" / "events" / "valid"

_KEY = re.compile(r"^([A-Za-z0-9_][A-Za-z0-9_.\-]*):(?:\s+(.*))?$")


class CatalogError(ValueError):
    pass


# --- Parser ---------------------------------------------------------------

def _strip_comment(value):
    quote = None
    for i, ch in enumerate(value):
        if quote:
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
        elif ch == "#" and (i == 0 or value[i - 1] in " \t"):
            return value[:i].rstrip()
    return value.rstrip()


def _scalar(raw, lineno):
    if raw == "":
        return None
    if raw == "[]":
        return []
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        inner = raw[1:-1]
        if raw[0] == "'":
            return inner.replace("''", "'")
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if raw[0] in "[{&*!|>%@`":
        raise CatalogError(f"Zeile {lineno}: nicht unterstuetzte YAML-Syntax: {raw!r}")
    return raw


def _ist_listenzeile(inhalt):
    return inhalt == "-" or inhalt.startswith("- ")


def _liste(zeilen, pos, indent):
    werte = []
    while pos < len(zeilen) and zeilen[pos][1] == indent and _ist_listenzeile(zeilen[pos][2]):
        lineno, _, inhalt = zeilen[pos]
        rest = inhalt[1:].strip()
        if not rest:
            raise CatalogError(f"Zeile {lineno}: leerer Listeneintrag")
        if _KEY.match(rest):
            raise CatalogError(f"Zeile {lineno}: Listen aus Mappings werden nicht unterstuetzt")
        werte.append(_scalar(rest, lineno))
        pos += 1
    if pos < len(zeilen) and zeilen[pos][1] > indent:
        raise CatalogError(f"Zeile {zeilen[pos][0]}: fehlerhafte Einrueckung")
    return werte, pos


def _mapping(zeilen, pos, indent):
    result = {}
    while pos < len(zeilen) and zeilen[pos][1] == indent:
        lineno, _, inhalt = zeilen[pos]
        if _ist_listenzeile(inhalt):
            raise CatalogError(f"Zeile {lineno}: Listeneintrag ohne Schluessel")
        match = _KEY.match(inhalt)
        if not match:
            raise CatalogError(f"Zeile {lineno}: kein 'schluessel: wert' erkannt: {inhalt!r}")
        key, roh = match.group(1), match.group(2)
        if key in result:
            raise CatalogError(f"Zeile {lineno}: Schluessel doppelt: {key!r}")
        pos += 1
        if roh is not None and roh.strip() != "":
            result[key] = _scalar(roh.strip(), lineno)
        elif pos < len(zeilen) and zeilen[pos][1] > indent:
            result[key], pos = _block(zeilen, pos)
        else:
            result[key] = None
    if pos < len(zeilen) and zeilen[pos][1] > indent:
        raise CatalogError(f"Zeile {zeilen[pos][0]}: fehlerhafte Einrueckung")
    return result, pos


def _block(zeilen, pos):
    indent = zeilen[pos][1]
    if _ist_listenzeile(zeilen[pos][2]):
        return _liste(zeilen, pos, indent)
    return _mapping(zeilen, pos, indent)


def loads(text):
    zeilen = []
    for lineno, roh in enumerate(text.splitlines(), start=1):
        fuehrend = roh[: len(roh) - len(roh.lstrip())]
        if "\t" in fuehrend:
            raise CatalogError(f"Zeile {lineno}: Tabs zur Einrueckung nicht erlaubt")
        inhalt = _strip_comment(roh.strip())
        if inhalt:
            zeilen.append((lineno, len(fuehrend), inhalt))
    if not zeilen:
        return {}
    wert, pos = _block(zeilen, 0)
    if pos != len(zeilen):
        raise CatalogError(f"Zeile {zeilen[pos][0]}: fehlerhafte Einrueckung")
    if not isinstance(wert, dict):
        raise CatalogError("Wurzel muss ein Mapping sein")
    return wert


def load(path):
    return loads(Path(path).read_text(encoding="utf-8"))


# --- Pruefung -------------------------------------------------------------

@dataclass
class Report:
    fehler: list = field(default_factory=list)
    offen: list = field(default_factory=list)
    eintraege: int = 0


def _bekannte_ereignisse(workspace_root):
    verzeichnis = workspace_root / FIXTURES
    if not verzeichnis.is_dir():
        return None
    namen = set()
    for datei in sorted(verzeichnis.glob("*.json")):
        namen.add(json.loads(datei.read_text(encoding="utf-8"))["event_type"])
    return namen


def _liste_von(felder, schluessel):
    wert = felder.get(schluessel)
    return wert if isinstance(wert, list) else []


def _pruefe_eintrag(key, felder, plattform_root, workspace_root, bekannte, report, slo_refs, owner_offen):
    for schluessel in PFLICHT:
        if schluessel not in felder:
            report.fehler.append(f"{key}: Pflichtschluessel '{schluessel}' fehlt")

    if "rolle_in_kette" in felder and felder["rolle_in_kette"] not in ROLLEN:
        report.fehler.append(
            f"{key}: rolle_in_kette {felder['rolle_in_kette']!r} unbekannt (erlaubt: {', '.join(ROLLEN)})"
        )
    if "status" in felder and felder["status"] not in STATUS:
        report.fehler.append(f"{key}: status {felder['status']!r} unbekannt (erlaubt: {', '.join(STATUS)})")

    for liste in LISTEN:
        if liste in felder and not isinstance(felder[liste], list):
            report.fehler.append(f"{key}: '{liste}' muss eine Liste sein")

    for vertrag in _liste_von(felder, "vertraege"):
        if not VERTRAG.match(str(vertrag)):
            report.fehler.append(f"{key}: Vertrag {vertrag!r} hat kein Format 'name/vN'")

    if bekannte is not None:
        for ereignis in _liste_von(felder, "produziert_ereignisse") + _liste_von(felder, "konsumiert_ereignisse"):
            if ereignis not in bekannte:
                report.fehler.append(f"{key}: Ereignis {ereignis!r} nicht in sdlc-contracts/fixtures/events/valid")

    if "ordner" in felder:
        ordner = felder["ordner"]
        if not isinstance(ordner, str) or (
            felder.get("status") != "archiviert" and not (workspace_root / ordner).is_dir()
        ):
            report.fehler.append(f"{key}: Projektordner existiert nicht: {ordner}")

    if "repo_remote" in felder:
        remote = felder["repo_remote"]
        if remote == UNBEKANNT:
            report.offen.append(f"{key}: repo_remote 'unbekannt'")
        elif not isinstance(remote, str) or not remote.startswith("https://"):
            report.fehler.append(f"{key}: repo_remote muss eine https-URL oder 'unbekannt' sein")

    if "owner" in felder:
        owner = felder["owner"]
        if owner == PLATZHALTER_OWNER:
            owner_offen.append(key)
        elif not isinstance(owner, str) or not owner.strip():
            report.fehler.append(f"{key}: owner ist leer")

    for feld in PFADE:
        if feld not in felder or felder[feld] in (None, ""):
            continue
        wert = felder[feld]
        if not isinstance(wert, str):
            report.fehler.append(f"{key}: {feld} muss ein Pfad sein")
            continue
        if not (plattform_root / wert).is_file():
            report.fehler.append(f"{key}: {feld}-Pfad existiert nicht: {wert}")
        if feld == "slo":
            slo_refs.add(Path(os.path.normpath(wert)).as_posix())


def check(plattform_root, workspace_root, catalog=None):
    plattform_root = Path(plattform_root)
    workspace_root = Path(workspace_root)
    catalog = Path(catalog) if catalog else plattform_root / "catalog.yaml"
    report = Report()

    try:
        data = load(catalog)
    except (OSError, CatalogError) as exc:
        report.fehler.append(f"{catalog.name}: {exc}")
        return report

    projekte = data.get("projekte")
    if not isinstance(projekte, dict):
        report.fehler.append("catalog.yaml: Schluessel 'projekte' fehlt oder ist kein Mapping")
        return report

    try:
        bekannte = _bekannte_ereignisse(workspace_root)
    except (OSError, ValueError, KeyError) as exc:
        report.fehler.append(f"Ereignisfixtures nicht lesbar: {exc}")
        bekannte = set()
    if bekannte is None:
        report.fehler.append(f"Fixture-Verzeichnis fehlt: {workspace_root / FIXTURES}")
        bekannte = set()

    slo_refs = set()
    owner_offen = []
    for key, felder in projekte.items():
        report.eintraege += 1
        if not isinstance(felder, dict):
            report.fehler.append(f"{key}: Eintrag ist kein Mapping")
            continue
        _pruefe_eintrag(key, felder, plattform_root, workspace_root, bekannte, report, slo_refs, owner_offen)

    if owner_offen:
        report.offen.append(
            f"owner '{PLATZHALTER_OWNER}' bei {len(owner_offen)} Eintraegen: {', '.join(owner_offen)}"
        )

    slo_dir = plattform_root / "observability" / "slo"
    if slo_dir.is_dir():
        for datei in sorted(slo_dir.glob("*.yaml")):
            rel = datei.relative_to(plattform_root).as_posix()
            if rel not in slo_refs:
                report.fehler.append(f"{rel}: slo-Datei ohne Katalogeintrag")

    return report


def _zeige(report, katalog):
    print(f"Dienstkatalog: {katalog}")
    print(f"Eintraege: {report.eintraege}")
    for fehler in report.fehler:
        print(f"FEHLER: {fehler}")
    for offen in report.offen:
        print(f"OFFEN:  {offen}")
    print(
        f"Zusammenfassung: {report.eintraege} Eintraege, {len(report.fehler)} Fehler, "
        f"{len(report.offen)} offene Hinweise"
    )
    print("Ergebnis: " + ("FEHLER" if report.fehler else "OK"))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) > 1:
        print("Aufruf: python scripts/catalog-check.py [catalog.yaml]", file=sys.stderr)
        return 2
    if argv:
        katalog = Path(argv[0]).resolve()
    else:
        katalog = Path(__file__).resolve().parent.parent / "catalog.yaml"
    if not katalog.is_file():
        print(f"Katalog nicht gefunden: {katalog}", file=sys.stderr)
        return 2
    report = check(katalog.parent, katalog.parent.parent, katalog)
    _zeige(report, katalog)
    return 1 if report.fehler else 0


if __name__ == "__main__":
    sys.exit(main())
