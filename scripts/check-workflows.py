"""Prüft die Workflow-Dateien unter .github/workflows (WS-12 T3; A-5, A-6, AK-2).

Prüfungen:
1. Dateien in REQUIRED_REUSABLE müssen `on: workflow_call` deklarieren.
2. Jede `uses:`-Referenz ist auf einen Tag oder SHA gepinnt (kein @main, kein fehlendes @).
   Lokale Referenzen (./...) sind ausgenommen.
3. Keine Klartext-Geheimnisse: bekannte Token-Formate in beliebigen Werten sowie Literalwerte
   unter Schlüsseln wie password, token, secret, api-key. Ausdrücke ${{ ... }} sind erlaubt.
4. Ereignisse: Jeder Workflow aus REQUIRED_EVENTS enthält in einem Wert (z. B. einem run-Block)
   den Text `event_type: "<typ>"` für jedes genannte Ereignis. Kommentare zählen nicht (WS-21 T6, WS-22 T4).
   Fehlt die Datei im Verzeichnis, meldet diese Prüfung nichts; das deckt der Test am echten Verzeichnis ab.

YAML-Parser: PyYAML ist in dieser Umgebung nicht installiert. Genutzt wird js-yaml aus einem
vorhandenen node_modules (nur lesend, über node). Pfad: Umgebungsvariable SDLC_JS_YAML
(Verzeichnis des Pakets js-yaml) oder der Standardpfad unten.

Aufruf:  python scripts/check-workflows.py [--dir <Verzeichnis>]
Exit:    0 = keine Befunde, 1 = Befunde, 2 = Parser- oder Lesefehler
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_DIR = Path(__file__).resolve().parents[1] / ".github" / "workflows"
DEFAULT_JS_YAML = Path(r"C:\Develop\SDLC\SpecLab\frontend\node_modules\js-yaml")
REQUIRED_REUSABLE = ("security.yml",)
# Ereignisse, die ein Workflow senden muss (Struktur, nicht Ausführung)
REQUIRED_EVENTS = {
    "test-stages.yml": ("test.completed",),
    "deploy.yml": ("release.deployed", "release.rolled_back"),
}

PINNED_REF = re.compile(
    r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(/[A-Za-z0-9_./-]+)?@(v?\d+(\.\d+){0,2}|[0-9a-f]{40})$"
)
TOKEN_FORMATS = [
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{22,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
SECRET_KEY = re.compile(r"(?i)(password|passwd|secret|token|api[_-]?key)")
EXPRESSION = re.compile(r"^\s*\$\{\{.*\}\}\s*$")

NODE_PARSE = (
    "const y=require(process.env.SDLC_JS_YAML);"
    "let d='';process.stdin.setEncoding('utf8');"
    "process.stdin.on('data',c=>d+=c);"
    "process.stdin.on('end',()=>process.stdout.write(JSON.stringify(y.load(d))||''));"
)


class YamlError(Exception):
    pass


def parse_yaml(text):
    module = os.environ.get("SDLC_JS_YAML", str(DEFAULT_JS_YAML))
    env = dict(os.environ, SDLC_JS_YAML=module)
    result = subprocess.run(
        ["node", "-e", NODE_PARSE],
        input=text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=False,
    )
    if result.returncode != 0:
        raise YamlError(result.stderr.strip() or "node-Parser fehlgeschlagen")
    if not result.stdout.strip():
        return None
    return json.loads(result.stdout)


def walk(node, path=""):
    """Liefert (Ort, Schlüssel, Wert) für jeden Skalar; Schlüssel ist None bei Listenelementen."""
    if isinstance(node, dict):
        for key, value in node.items():
            here = f"{path}/{key}"
            if isinstance(value, (dict, list)):
                yield from walk(value, here)
            else:
                yield here, key, value
    elif isinstance(node, list):
        for index, value in enumerate(node):
            here = f"{path}[{index}]"
            if isinstance(value, (dict, list)):
                yield from walk(value, here)
            else:
                yield here, None, value


def workflow_call_problems(doc, name):
    on = doc.get("on") if isinstance(doc, dict) else None
    if on == "workflow_call" or (isinstance(on, dict) and "workflow_call" in on):
        return []
    return [f"{name}: fehlt 'on: workflow_call' (wiederverwendbarer Workflow)"]


def unpinned_problems(doc, name):
    problems = []
    for where, key, value in walk(doc):
        if key != "uses" or not isinstance(value, str) or value.startswith("./"):
            continue
        if not PINNED_REF.match(value):
            problems.append(f"{name}: {where}: nicht auf feste Version gepinnt: uses: {value}")
    return problems


def secret_problems(doc, name):
    problems = []
    for where, key, value in walk(doc):
        if not isinstance(value, str) or not value.strip():
            continue
        if any(pattern.search(value) for pattern in TOKEN_FORMATS):
            problems.append(f"{name}: {where}: Klartext-Geheimnis (Token-Format)")
        elif key is not None and SECRET_KEY.search(str(key)) and not EXPRESSION.match(value):
            if where.endswith("/permissions/id-token") and value.strip() in {"read", "write", "none"}:
                continue
            problems.append(f"{name}: {where}: Klartext-Wert unter Schlüssel '{key}'")
    return problems


def event_problems(doc, name, events):
    texts = [value for _, _, value in walk(doc) if isinstance(value, str)]
    problems = []
    for event in events:
        marker = f'event_type: "{event}"'
        if not any(marker in text for text in texts):
            problems.append(f"{name}: Ereignis {event} wird nicht gesendet (kein Schritt mit {marker})")
    return problems


def check_file(path, required):
    doc = parse_yaml(path.read_text(encoding="utf-8")) or {}
    problems = []
    if path.name in required:
        problems += workflow_call_problems(doc, path.name)
    problems += unpinned_problems(doc, path.name)
    problems += secret_problems(doc, path.name)
    problems += event_problems(doc, path.name, REQUIRED_EVENTS.get(path.name, ()))
    return problems


def check_directory(directory, required=REQUIRED_REUSABLE):
    directory = Path(directory)
    problems = []
    for name in required:
        if not (directory / name).exists():
            problems.append(f"{name}: Datei fehlt")
    for path in sorted(directory.glob("*.yml")) + sorted(directory.glob("*.yaml")):
        problems += check_file(path, required)
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prüft die Workflow-Dateien (WS-12 T3).")
    parser.add_argument("--dir", default=str(DEFAULT_DIR), help="Verzeichnis mit den Workflows")
    args = parser.parse_args(argv)
    try:
        problems = check_directory(args.dir)
    except (YamlError, OSError) as error:
        print(f"Fehler: {error}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"OK: keine Befunde in {args.dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
