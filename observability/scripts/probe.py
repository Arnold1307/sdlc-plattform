#!/usr/bin/env python3
"""Synthetischer Prober (WS-23 T7, A-7).

Ruft je Dienst mit probe-Angaben in slo/<dienst>.yaml die Health-URL und
optional einen fachlichen Endpunkt auf. Jede Pruefung wird als JSON-Zeile
ausgegeben. Ein Ausfall (Verbindung, Timeout, unerwarteter Status) wird
gemeldet, auch wenn keine Nutzerlast anliegt.

Aufruf (aus sdlc-plattform/observability):
    python scripts/probe.py --once            # einmal pruefen, Exit 1 bei Ausfall
    python scripts/probe.py --interval 60     # minuetlich, bis Strg+C

Nur Standardbibliothek. Keine Zugangsdaten; Prüfungen laufen ohne Authentifizierung.
Die Anbindung an Alarme (Pushgateway oder Scrape) ist offen (WS-23 T4 / A-7).
"""

import argparse
import json
import socket
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import slo_yaml  # noqa: E402

OBSERVABILITY_DIR = SCRIPTS_DIR.parent


def check_url(url, expect=None, timeout=5.0):
    """Ruft eine URL auf. expect: erwarteter HTTP-Status oder None (dann 2xx)."""
    started = time.monotonic()
    status = None
    error = None
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        status = exc.code
        exc.close()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        error = f"{type(exc).__name__}: {exc}"
    duration = round(time.monotonic() - started, 3)
    if error is not None:
        ok = False
    elif expect is None:
        ok = 200 <= status < 300
    else:
        ok = status == expect
    return {"url": url, "status": status, "ok": ok, "error": error, "duration_s": duration}


def probe_service(name, probe_cfg, timeout=5.0):
    """Prueft Health und (falls angegeben) den fachlichen Endpunkt eines Dienstes."""
    results = []
    if not probe_cfg:
        return results
    if probe_cfg.get("health_url"):
        result = check_url(probe_cfg["health_url"], None, timeout)
        results.append({"service": name, "check": "health", **result})
    if probe_cfg.get("functional_url"):
        result = check_url(probe_cfg["functional_url"], probe_cfg.get("functional_expect"), timeout)
        results.append({"service": name, "check": "functional", **result})
    return results


def targets_from_dir(slo_dir):
    """Liest alle slo/*.yaml und liefert die Pruefziele ohne Netzwerkzugriff."""
    targets = []
    for path in sorted(Path(slo_dir).glob("*.yaml")):
        cfg = slo_yaml.load(path)
        name = cfg.get("service", path.stem)
        probe_cfg = cfg.get("probe") or {}
        if probe_cfg.get("health_url"):
            targets.append({"service": name, "check": "health", "url": probe_cfg["health_url"], "expect": None})
        if probe_cfg.get("functional_url"):
            targets.append({
                "service": name,
                "check": "functional",
                "url": probe_cfg["functional_url"],
                "expect": probe_cfg.get("functional_expect"),
            })
    return targets


def run_once(targets, timeout=5.0):
    results = []
    for target in targets:
        result = check_url(target["url"], target["expect"], timeout)
        results.append({"service": target["service"], "check": target["check"], **result})
    return results


def _emit(results):
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for result in results:
        print(json.dumps({"ts": stamp, **result}, ensure_ascii=False), flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--slo-dir", default=str(OBSERVABILITY_DIR / "slo"))
    parser.add_argument("--once", action="store_true", help="einmal pruefen; Exit 1 bei mindestens einem Ausfall")
    parser.add_argument("--interval", type=float, default=60.0, help="Sekunden zwischen Laeufen (Standard 60)")
    parser.add_argument("--timeout", type=float, default=5.0, help="Timeout je Anfrage in Sekunden")
    parser.add_argument("--service", action="append", help="nur diesen Dienst pruefen (wiederholbar)")
    args = parser.parse_args(argv)

    targets = targets_from_dir(args.slo_dir)
    if args.service:
        targets = [t for t in targets if t["service"] in args.service]

    if args.once:
        results = run_once(targets, args.timeout)
        _emit(results)
        return 0 if all(r["ok"] for r in results) else 1

    try:
        while True:
            _emit(run_once(targets, args.timeout))
            time.sleep(args.interval)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())
