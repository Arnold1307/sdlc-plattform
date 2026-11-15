#!/usr/bin/env python3
"""Erzeugt Prometheus-Regeln aus slo.yaml (WS-23 T3, A-3, AK-1).

Je Dienst und je Ziel entstehen zwei Burn-Rate-Alarme nach dem
Multi-Window-Muster (Google SRE Workbook):

- schnell: Faktor 14.4, Fenster 1h UND 5m, Schwere critical
- langsam: Faktor 6,    Fenster 6h UND 30m, Schwere warning

Zusaetzlich je Dienst mit Metriken:
- Erreichbarkeit: up{service="..."} == 0 fuer 1 Minute (critical)
- Fehlerquote ueber Schwelle: 5xx-Anteil 10 Minuten > 5 % (info, keine Benachrichtigung)

Aufruf (aus sdlc-plattform/observability):
    python scripts/slo-rules.py
    python scripts/slo-rules.py --slo-dir slo --out-dir alerting/rules

Hinweis: Die Ausgabe ist eine Teilmenge von YAML. Die Regeldatei wird mit
promtool geprueft, sobald promtool verfuegbar ist (offen).
"""

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import slo_yaml  # noqa: E402

OBSERVABILITY_DIR = SCRIPTS_DIR.parent

SLO_WINDOW = "28d"
SPEEDS = {
    "fast": {"factor": 14.4, "long": "1h", "short": "5m", "severity": "critical", "text": "schnell"},
    "slow": {"factor": 6, "long": "6h", "short": "30m", "severity": "warning", "text": "langsam"},
}
ERROR_WINDOW = "10m"
ERROR_RATIO_THRESHOLD = 0.05
SERVICE_RE = re.compile(r"^[a-z][a-z0-9-]*$")
METRIC_RE = re.compile(r"^[a-zA-Z_:][a-zA-Z0-9_:]*$")
KNOWN_OBJECTIVES = ("availability", "latency")


class NoMetricsError(Exception):
    """Dienst hat keine Metrik-Angaben; es entstehen keine Regeln."""


def _num(value):
    return f"{value:g}"


def validate(cfg):
    service = cfg.get("service")
    if not isinstance(service, str) or not SERVICE_RE.match(service):
        raise ValueError(f"service muss ein Kleinbuchstaben-Bezeichner sein, ist {service!r}")
    if cfg.get("window") != SLO_WINDOW:
        raise ValueError(f"{service}: window muss {SLO_WINDOW!r} sein, ist {cfg.get('window')!r}")
    objectives = cfg.get("objectives")
    if not isinstance(objectives, dict) or not objectives:
        raise ValueError(f"{service}: objectives fehlt oder ist leer")
    for name, obj in objectives.items():
        if name not in KNOWN_OBJECTIVES:
            raise ValueError(f"{service}: unbekanntes Ziel {name!r}")
        if not isinstance(obj, dict):
            raise ValueError(f"{service}/{name}: Ziel muss ein Mapping sein")
        target = obj.get("target")
        if not isinstance(target, (int, float)) or isinstance(target, bool) or not 0 < target < 1:
            raise ValueError(f"{service}/{name}: target muss zwischen 0 und 1 (exklusiv) liegen, ist {target!r}")
        if name == "latency":
            threshold = obj.get("threshold_seconds")
            if not isinstance(threshold, (int, float)) or isinstance(threshold, bool) or threshold <= 0:
                raise ValueError(f"{service}/latency: threshold_seconds muss > 0 sein")
    metrics = cfg.get("metrics")
    if metrics is not None:
        if not isinstance(metrics, dict) or not metrics.get("requests_total"):
            raise ValueError(f"{service}: metrics.requests_total fehlt")
        if "availability" in objectives and not metrics.get("error_selector"):
            raise ValueError(f"{service}: metrics.error_selector fehlt (fuer availability)")
        if "latency" in objectives and not metrics.get("requests_bucket"):
            raise ValueError(f"{service}: metrics.requests_bucket fehlt (fuer latency)")
    budget_metric = cfg.get("gateway_budget_metric")
    if budget_metric is not None:
        if not isinstance(budget_metric, dict) or not METRIC_RE.fullmatch(str(budget_metric.get("name", ""))):
            raise ValueError(f"{service}: gateway_budget_metric.name muss ein Prometheus-Metrikname sein")
        threshold = budget_metric.get("threshold")
        if not isinstance(threshold, (int, float)) or isinstance(threshold, bool) or threshold <= 0:
            raise ValueError(f"{service}: gateway_budget_metric.threshold muss > 0 sein")


def _selector(service, extra=None):
    parts = [f'service="{service}"']
    if extra:
        parts.append(extra)
    return "{" + ", ".join(parts) + "}"


def _bad_ratio(cfg, objective, window):
    """PromQL-Ausdruck fuer den Anteil schlechter Anfragen im Fenster."""
    service = cfg["service"]
    metrics = cfg["metrics"]
    total = f"sum(rate({metrics['requests_total']}{_selector(service)}[{window}]))"
    if objective == "availability":
        bad = f"sum(rate({metrics['requests_total']}{_selector(service, metrics['error_selector'])}[{window}]))"
        return f"{bad} / {total}"
    threshold = _num(cfg["objectives"]["latency"]["threshold_seconds"])
    le_matcher = 'le="' + threshold + '"'
    good = f"sum(rate({metrics['requests_bucket']}{_selector(service, le_matcher)}[{window}]))"
    return f"1 - ({good} / {total})"


def _budget(cfg, objective):
    return 1 - float(cfg["objectives"][objective]["target"])


def _burn_alert(cfg, objective, speed):
    spec = SPEEDS[speed]
    budget = _budget(cfg, objective)
    service = cfg["service"]
    long_ratio = _bad_ratio(cfg, objective, spec["long"])
    short_ratio = _bad_ratio(cfg, objective, spec["short"])
    threshold = f"{_num(spec['factor'])} * {_num(budget)}"
    expr = f"({long_ratio} > {threshold}) and ({short_ratio} > {threshold})"
    return {
        "alert": f"SLO_{service.replace('-', '_')}_{objective}_{speed}",
        "expr": expr,
        "labels": {
            "service": service,
            "objective": objective,
            "speed": speed,
            "severity": spec["severity"],
            "kind": "burn",
        },
        "annotations": {
            "summary": f"{service}: Fehlerbudget ({objective}) verbraucht sich {spec['factor']}-fach ({spec['text']})",
            "description": (
                f"Burn-Rate {spec['factor']} ueber {spec['long']} und {spec['short']}. "
                f"Ziel {cfg['objectives'][objective]['target']} im Fenster {SLO_WINDOW}. "
                "Runbook: observability/runbooks/" + service + ".md"
            ),
        },
    }


def build_alerts(cfg):
    validate(cfg)
    if cfg.get("metrics") is None:
        raise NoMetricsError(cfg.get("service", "?"))
    service = cfg["service"]
    alerts = []
    for objective in cfg["objectives"]:
        for speed in SPEEDS:
            alerts.append(_burn_alert(cfg, objective, speed))

    alerts.append({
        "alert": f"SLO_{service.replace('-', '_')}_nicht_erreichbar",
        "expr": f'up{{service="{service}"}} == 0',
        "for": "1m",
        "labels": {"service": service, "severity": "critical", "kind": "erreichbarkeit"},
        "annotations": {
            "summary": f"{service} ist nicht erreichbar",
            "description": "Scrape schlaegt seit 1 Minute fehl. Runbook: observability/runbooks/" + service + ".md",
        },
    })

    if "availability" in cfg["objectives"]:
        alerts.append({
            "alert": f"SLO_{service.replace('-', '_')}_fehlerquote",
            "expr": f"{_bad_ratio(cfg, 'availability', ERROR_WINDOW)} > {_num(ERROR_RATIO_THRESHOLD)}",
            "for": "5m",
            "labels": {"service": service, "severity": "info", "kind": "fehlerquote"},
            "annotations": {
                "summary": f"{service}: 5xx-Anteil ueber {ERROR_RATIO_THRESHOLD:.0%}",
                "description": "Nur Dashboard, keine Benachrichtigung (siehe Spec WS-23, Risiko Alarmflut).",
            },
        })

    budget_metric = cfg.get("gateway_budget_metric")
    if budget_metric is not None:
        alerts.append({
            "alert": f"SLO_{service.replace('-', '_')}_gateway_budget",
            "expr": f"{budget_metric['name']}{_selector(service)} >= {_num(budget_metric['threshold'])}",
            "for": "5m",
            "labels": {"service": service, "severity": "warning", "kind": "budget"},
            "annotations": {
                "summary": f"{service}: Gateway-Budgetauslastung ueber {budget_metric['threshold']}",
                "description": "Hoechste Monatsquote der explizit konfigurierten Budgets. Runbook: observability/runbooks/"
                + service + ".md",
            },
        })
    return alerts


def _q(value):
    return json.dumps(str(value), ensure_ascii=False)


def render_rule_file(cfg):
    service = cfg["service"]
    lines = ["# Generiert durch observability/scripts/slo-rules.py aus slo.yaml. Nicht von Hand aendern.",
             "groups:",
             f"  - name: slo-{service}",
             "    rules:"]
    for alert in build_alerts(cfg):
        lines.append(f"      - alert: {alert['alert']}")
        lines.append(f"        expr: {_q(alert['expr'])}")
        if "for" in alert:
            lines.append(f"        for: {alert['for']}")
        lines.append("        labels:")
        for key, value in alert["labels"].items():
            lines.append(f"          {key}: {_q(value)}")
        lines.append("        annotations:")
        for key, value in alert["annotations"].items():
            lines.append(f"          {key}: {_q(value)}")
    return "\n".join(lines) + "\n"


def load(path):
    return slo_yaml.load(path)


def generate(slo_dir, out_dir):
    """Schreibt slo-<dienst>.yml je Dienst. Gibt (geschriebene Pfade, Warnungen) zurueck."""
    slo_dir = Path(slo_dir)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    written, warnings = [], []
    for stale in out_dir.glob("slo-*.yml"):
        stale.unlink()
    for path in sorted(slo_dir.glob("*.yaml")):
        cfg = load(path)
        try:
            text = render_rule_file(cfg)
        except NoMetricsError:
            warnings.append(f"{cfg.get('service', path.stem)}: keine Metriken, keine Regeln erzeugt")
            continue
        target = out_dir / f"slo-{cfg['service']}.yml"
        target.write_text(text, encoding="utf-8")
        written.append(target)
    return written, warnings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--slo-dir", default=str(OBSERVABILITY_DIR / "slo"))
    parser.add_argument("--out-dir", default=str(OBSERVABILITY_DIR / "alerting" / "rules"))
    args = parser.parse_args(argv)
    written, warnings = generate(args.slo_dir, args.out_dir)
    for path in written:
        print(f"geschrieben: {path}")
    for warning in warnings:
        print(f"WARNUNG: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
