"""Eine Änderung läuft durch alle Phasenwerkzeuge: vom Design bis zur Kennzahl.

Aufruf:  python chain-demo/run.py [--tools <ordner mit den Repos>] [--out <ordner>]

Echt sind alle Werkzeuge, ihre Prüfungen und ihre Ereignisse. Erfunden sind der Shop, die Scan-Berichte und
Prometheus. Ausgerollt wird nichts: Slipway bekommt statt Docker eine Attrappe. Braucht Python 3.12, PyYAML,
jsonschema und Git, aber weder Docker noch Netz.
"""

import argparse
import contextlib
import importlib
import io
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from datetime import date, datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve()
TOOLS = ("Keystone", "Foundry", "Crucible", "Aegis", "Slipway", "Sentinel", "Phoenix", "Portcullis", "Tidemark")
SPEC = """# Storno
### AK-1 Storno vor Versand
- **Kritisch** ja
### AK-2 Erstattung am selben Tag
"""
JUNIT = """<testsuite><testcase classname="Storno" name="[AK-1] storniert vor Versand"/>
<testcase classname="Storno" name="[AK-2] erstattet am selben Tag"/></testsuite>"""
PYTHON = f"'{Path(sys.executable).as_posix()}'" if " " in sys.executable else Path(sys.executable).as_posix()
PASSED: list[str] = []


def tool(name: str, expected: int, *args) -> str:
    """Startet ein Werkzeug und bricht ab, wenn es anders antwortet als erwartet."""
    output, main = io.StringIO(), importlib.import_module(f"{name}.cli").main
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
        code = main([str(arg) for arg in args])
    if code != expected:
        sys.exit(f"{output.getvalue()}\n{name} {args[0]}: Exit-Code {code} statt {expected}")
    return output.getvalue()


def step(text: str) -> None:
    PASSED.append(text)
    print(f"{len(PASSED):>2}. {text}")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=Demo", "-c", "user.email=demo@example.org", *args],
                          check=True, capture_output=True, text=True).stdout.strip()


def write(path: Path, content) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else json.dumps(content, ensure_ascii=False), encoding="utf-8")
    return path


def shop(repo: Path) -> None:
    write(repo / "spec.md", SPEC)
    write(repo / "junit.xml", JUNIT)
    write(repo / "build.py", "import pathlib\nv = pathlib.Path('VERSION').read_text()\n"
                             "p = pathlib.Path('dist'); p.mkdir(exist_ok=True); (p / 'app.txt').write_text(v)\n")
    write(repo / "tests.py", "import pathlib, shutil\nr = pathlib.Path('results'); r.mkdir(exist_ok=True)\n"
                             "shutil.copy('junit.xml', r / 'junit.xml')\n")
    write(repo / ".gitignore", "dist/\nout/\nresults/\n")
    write(repo / "docker-compose.yml", "services:\n  db:\n    environment:\n      PASS: ${DB_PASSWORD:?setzen}\n")
    write(repo / "crucible.toml", "".join(f'[stages.{stage}]\ncommand = "{PYTHON} tests.py"\nresults = "results"\n'
                                          for stage in ("unit", "service", "contract", "e2e")))
    git(repo, "init", "-q")


def set_version(repo: Path, version: str) -> str:
    write(repo / "VERSION", version)
    write(repo / "foundry.toml", f'[repo]\nname = "shop-backend"\nversion = "{version}"\n\n[[component]]\n'
                                 f'name = "backend"\nbuild = "{PYTHON} build.py"\nartifact = "dist/app.txt"\n')
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", f"feat: Version {version}")
    return git(repo, "rev-parse", "HEAD")


def design(repo: Path, out: Path, log: Path) -> None:
    tool("keystone", 0, "adr", "Storno nur vor Versand", "--repo", repo)
    tool("keystone", 0, "dossier", "Storno", "--product", "shop", "--spec", "shop/storno", "--repo", repo)
    path = repo / "docs/design/DES-shop-1.md"
    text = path.read_text("utf-8").replace("adrs: []", "adrs: [ADR-001]").replace("entwurf", "freigegeben")
    path.write_text(text, encoding="utf-8")
    write(repo / "docs/design/threats.yaml",
          "- id: T-shop-1\n  design_ref: DES-shop-1@1\n  stride: Repudiation\n  assumption: Storno ohne Begründung\n"
          f"  status: akzeptiert\n  accepted_by: sam@example.org\n  review_on: {date.today() + timedelta(days=180)}\n")
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    approvals = [{"login": "ada", "group": "architektur", "at": now}]
    call = ("publish", "DES-shop-1@1", "--repo", repo, "--approvals", out / "approvals.json", "--author", "dev",
            "--commit", "a" * 40, "--events", log)
    write(out / "approvals.json", approvals)
    tool("keystone", 1, *call)
    step("Keystone: ohne Zustimmung von Security keine Freigabe")
    write(out / "approvals.json", [*approvals, {"login": "sam", "group": "security", "at": now}])
    tool("keystone", 0, *call)
    step("Keystone: Design freigegeben, Risiko mit Ablaufdatum akzeptiert")


def app_events(contracts: Path, log: Path) -> None:
    """SpecLab und company-mcp laufen hier nicht. Ihre Ereignisse kommen aus den Fixtures des Vertrags."""
    for name in ("spec-approved", "llm-run"):
        event = json.loads((contracts / f"fixtures/events/valid/{name}.json").read_text("utf-8"))
        event["occurred_at"] = (datetime.now(timezone.utc) - timedelta(days=3)).isoformat(timespec="seconds")
        event["spec_ref"] = {"ref": "shop/storno", "version": 3, "checksum": "sha256:" + "0" * 64}
        with log.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(event, ensure_ascii=False) + "\n")


def build_and_prove(repo: Path, out: Path, log: Path, version: str) -> str:
    set_version(repo, version)
    tool("foundry", 0, "run", repo, "--events", log)
    lines = [json.loads(line) for line in log.read_text("utf-8").splitlines()]
    digest = [e for e in lines if e["event_type"] == "build.completed"][-1]["payload"]["artifact_digest"]
    for stage in ("unit", "service", "contract", "e2e"):
        tool("crucible", 0, "run", "--stage", stage, "--repo", repo, "--spec", repo / "spec.md", "--events", log,
             "--digest", digest)
    write(out / "reports/trivy.json", {"SchemaVersion": 2, "Results": [{"Target": "app", "Vulnerabilities": [
        {"VulnerabilityID": "CVE-2099-0001", "PkgName": "libshop", "InstalledVersion": "1.0", "FixedVersion": "1.1",
         "Severity": "CRITICAL"}]}]})
    for environment in ("staging", "production"):
        tool("aegis", 0 if (out / "vex").is_dir() else 1, "gate", out / "reports", "--vex", out / "vex", "--digest",
             digest, "--environment", environment)
        if not (out / "vex").is_dir():
            step("Aegis: kritische Lücke, Gate rot")
            tool("aegis", 0, "vex", "new", "EXC-shop-1", "CVE-2099-0001", "--product", "libshop", "--status",
                 "not_affected", "--reason", "vulnerable_code_not_in_execute_path", "--owner", "sam@example.org",
                 "--vex", out / "vex")
        tool("aegis", 0, "gate", out / "reports", "--vex", out / "vex", "--digest", digest, "--environment",
             environment, "--events", log)
    return digest


class Prometheus(BaseHTTPRequestHandler):
    """Antwortet auf jede Abfrage mit einer Fehlerquote von 0,1 %."""

    def do_GET(self):
        body = json.dumps({"status": "success", "data": {"resultType": "vector", "result": [
            {"metric": {}, "value": [time.time(), "0.001"]}]}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def budget(sentinel: Path, out: Path) -> Path:
    server = HTTPServer(("127.0.0.1", 0), Prometheus)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    target = out / "budget.json"
    tool("sentinel", 0, "budget", sentinel / "examples/slo/shop-backend.yaml", "--root", sentinel,
         "--prometheus", f"http://127.0.0.1:{server.server_port}", "--json", target)
    server.shutdown()
    server.server_close()
    return target


def release(out: Path, log: Path, version: str, digest: str, budget_file: Path) -> None:
    """Slipway entscheidet wirklich. Nur das Starten der Container ist eine Attrappe."""
    from slipway import deploy, environment, events

    write(out / "provenance.json", [{"verificationResult": {"statement": {
        "subject": [{"digest": {"sha256": digest.removeprefix("sha256:")}}]}}}])
    for name in ("staging", "production"):
        gate3_line = f"gate3_ref: SHOP-DEMO-{version}\n" if name == "production" else ""
        path = write(out / f"environments/{name}/shop-backend.yaml",
                     f"service: shop-backend\nversion: {version}\nimage: ghcr.io/example/shop-backend\n"
                     f"artifact_digest: {digest}\n{gate3_line}")
        call = ["check", path, "--events", log, "--provenance", out / "provenance.json", "--budget", budget_file]
        if name == "production":
            tool("slipway", 1, *call)
            with patch("slipway.cli._gate3_from_api", return_value={
                "version": f"SHOP-DEMO-{version}", "gate": 3, "status": "approved"
            }):
                tool("slipway", 0, *call, "--gate3-api", "https://speclab.example/api", "--json", out / "decision.json")
        else:
            tool("slipway", 0, *call, "--json", out / "decision.json")
        ok, items, _ = deploy.run(environment.load(path), events.read(log), json.loads(
            (out / "decision.json").read_text("utf-8")), up=lambda *_: True, probe=lambda: True,
            specs=["shop/storno@3"])
        if not ok:
            sys.exit(f"Slipway hat {version} in {name} nicht ausgerollt")
        events.append(log, *items)
        time.sleep(1.1)  # Ereignisse haben Sekunden, die Reihenfolge soll eindeutig sein


def incident(sentinel: Path, out: Path, log: Path) -> None:
    from phoenix import incident as incidents

    on_call = tool("sentinel", 0, "oncall", sentinel / "examples/oncall/team-shop.yaml", "--at",
                   "2026-12-22T03:00:00+01:00").strip().splitlines()[0]
    step(f"Sentinel: Bereitschaft hat {on_call}")
    folder = ["--folder", out / "incidents", "--events", log]
    write(out / "alert.json", {"alerts": [{
        "status": "firing", "startsAt": datetime.now(timezone.utc).isoformat(timespec="seconds"), "fingerprint": "f1",
        "labels": {"alertname": "Fehlerquote", "service": "shop-backend", "severity": "page"},
        "annotations": {"summary": "Storno antwortet mit Fehlern"}}]})
    tool("phoenix", 0, *folder, "alert", out / "alert.json", "--ic", "anna@example.org")
    store = incidents.Store(out / "incidents")
    name = f"INC-{datetime.now(timezone.utc):%Y}-1"
    release_id = store.load(name)["suspected_deployment"]["release_id"]
    step(f"Phoenix: Alarm eröffnet {name} und findet den Verdacht {release_id}")
    tool("phoenix", 0, *folder, "status", name, "RESOLVED", "--by", "anna@example.org", "--mitigation", "rollback")
    tool("phoenix", 1, *folder, "status", name, "CLOSED", "--by", "anna@example.org")
    item = store.load(name)
    item["caused_by_deployment"] = "ja"
    item["postmortem"].update(
        impact="Stornos schlugen fehl.", factors=["Zahlungsaufruf ohne Zeitgrenze"], went_well=["Schnell erkannt"],
        lessons=["Jeder Fremdaufruf braucht eine Zeitgrenze"], follow_up_ideas=["Storno in Warteschlange annehmen"],
        actions=[{"text": "Zeitgrenze setzen", "kind": "prevent", "owner": "team-shop",
                  "due": str(date.today() + timedelta(days=14))}])
    store.save(item)
    tool("phoenix", 0, *folder, "status", name, "CLOSED", "--by", "anna@example.org")
    step("Phoenix: geschlossen erst mit Ursache, Lehre und Maßnahme")


def writable(remove, path, _):
    Path(path).chmod(0o700)
    remove(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tools", type=Path, default=HERE.parents[2])
    parser.add_argument("--out", type=Path, default=HERE.parent / "out")
    args = parser.parse_args()
    root, out = args.tools.resolve(), args.out.resolve()
    missing = [name for name in (*TOOLS, "sdlc-contracts") if not (root / name).is_dir()]
    if missing:
        print(f"In {root} fehlen: {', '.join(missing)}", file=sys.stderr)
        return 2
    sys.path[:0] = [str(root / name / "src") for name in TOOLS] + [str(root / "sdlc-contracts/python/src")]
    os.environ["SDLC_INSTANCE"] = "chain-demo"
    if out.exists():
        shutil.rmtree(out, onexc=writable)
    repo, log = out / "shop", out / "events.jsonl"
    repo.mkdir(parents=True)

    shop(repo)
    tool("portcullis", 0, "scan", repo)
    step("Portcullis: kein Standardpasswort im Repo")
    design(repo, out, log)
    app_events(root / "sdlc-contracts", log)
    budget_file = budget(root / "Sentinel", out)
    step("Sentinel: Fehlerbudget ist da")
    for version in ("3.3.0", "3.4.0"):
        digest = build_and_prove(repo, out, log, version)
        step(f"Foundry, Crucible, Aegis: {version} gebaut, belegt und geprüft ({digest[:19]}…)")
        release(out, log, version, digest, budget_file)
        step(f"Slipway: {version} ohne Gate 3 abgelehnt, mit Gate 3 in Produktion")
    incident(root / "Sentinel", out, log)

    today = datetime.now(timezone.utc).date()
    report = tool("tidemark", 0, "report", log, "--from", today - timedelta(days=6), "--to", today, "--out",
                  out / "report")
    values = {m["id"]: m for m in json.loads((out / "report/metrics.json").read_text("utf-8"))["metrics"]}
    if (values["D-1"]["count"], values["D-3"]["value"]) != (2, 50.0):
        sys.exit(f"{report}\nErwartet waren 2 Auslieferungen und 50 % Fehlerrate")
    step("Tidemark: 2 Auslieferungen, 1 davon mit Incident, also 50 % Änderungsfehlerrate")
    step(f"sdlc-contracts: {check_events(log)}")
    print(f"\nKette in Ordnung. Ereignisse: {log}\nBericht: {out / 'report/report.html'}")
    return 0


def check_events(log: Path) -> str:
    from sdlc_contracts import events_cli

    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = events_cli.main(["check", str(log)])
    if code:
        sys.exit(output.getvalue())
    return output.getvalue().strip().splitlines()[-1]


if __name__ == "__main__":
    sys.exit(main())
