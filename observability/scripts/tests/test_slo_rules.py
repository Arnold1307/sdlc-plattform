"""Tests fuer slo-rules.py (WS-23 T3, A-3, AK-1).

Ausfuehren aus sdlc-plattform/observability:
    python -m unittest discover -s scripts/tests -v
"""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
OBS_DIR = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import slo_yaml  # noqa: E402

# slo-rules.py hat einen Bindestrich im Namen und ist daher nicht direkt importierbar.
_spec = importlib.util.spec_from_file_location("slo_rules", SCRIPTS_DIR / "slo-rules.py")
slo_rules = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(slo_rules)


def sample_cfg(**overrides):
    cfg = {
        "service": "speclab",
        "window": "28d",
        "metrics": {
            "requests_total": "http_server_requests_seconds_count",
            "requests_bucket": "http_server_requests_seconds_bucket",
            "error_selector": 'status=~"5.."',
        },
        "objectives": {
            "availability": {"target": 0.995},
            "latency": {"target": 0.95, "threshold_seconds": 0.5},
        },
    }
    cfg.update(overrides)
    return cfg


class SloYamlParserTest(unittest.TestCase):
    def test_parses_nested_mappings_scalars_and_comments(self):
        text = (
            "# Kommentar\n"
            "service: speclab\n"
            "window: 28d\n"
            "metrics:\n"
            "  requests_total: http_server_requests_seconds_count\n"
            "  error_selector: 'status=~\"5..\"'   # Kommentar nach Wert\n"
            "objectives:\n"
            "  availability:\n"
            "    target: 0.995\n"
            "  latency:\n"
            "    target: 0.95\n"
            "    threshold_seconds: 0.5\n"
            "    count: 3\n"
            "url: http://localhost:8081/actuator/health\n"
        )
        data = slo_yaml.loads(text)
        self.assertEqual(data["service"], "speclab")
        self.assertEqual(data["window"], "28d")
        self.assertEqual(data["metrics"]["error_selector"], 'status=~"5.."')
        self.assertEqual(data["objectives"]["availability"]["target"], 0.995)
        self.assertEqual(data["objectives"]["latency"]["threshold_seconds"], 0.5)
        self.assertEqual(data["objectives"]["latency"]["count"], 3)
        self.assertEqual(data["url"], "http://localhost:8081/actuator/health")

    def test_rejects_tabs_and_list_items(self):
        with self.assertRaises(slo_yaml.SloYamlError):
            slo_yaml.loads("service:\n\tx: 1\n")
        with self.assertRaises(slo_yaml.SloYamlError):
            slo_yaml.loads("items:\n  - a\n")


class BuildAlertsTest(unittest.TestCase):
    def test_ak1_two_burn_alerts_per_objective(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        burn = [a for a in alerts if a["labels"].get("kind") == "burn"]
        for objective in ("availability", "latency"):
            fast = [a for a in burn if a["labels"]["objective"] == objective and a["labels"]["speed"] == "fast"]
            slow = [a for a in burn if a["labels"]["objective"] == objective and a["labels"]["speed"] == "slow"]
            self.assertEqual(len(fast), 1, objective)
            self.assertEqual(len(slow), 1, objective)

    def test_fast_and_slow_use_standard_multiwindow_factors(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        fast = next(a for a in alerts if a["labels"].get("speed") == "fast" and a["labels"]["objective"] == "availability")
        slow = next(a for a in alerts if a["labels"].get("speed") == "slow" and a["labels"]["objective"] == "availability")
        self.assertIn("[1h]", fast["expr"])
        self.assertIn("[5m]", fast["expr"])
        self.assertIn("14.4", fast["expr"])
        self.assertEqual(fast["labels"]["severity"], "critical")
        self.assertIn("[6h]", slow["expr"])
        self.assertIn("[30m]", slow["expr"])
        self.assertIn("6 *", slow["expr"])
        self.assertEqual(slow["labels"]["severity"], "warning")

    def test_availability_expression_uses_error_budget_and_5xx_selector(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        fast = next(a for a in alerts if a["labels"].get("speed") == "fast" and a["labels"]["objective"] == "availability")
        # Budget 1 - 0.995 = 0.005, Schwelle 14.4 * 0.005
        self.assertIn("14.4 * 0.005", fast["expr"])
        self.assertIn('status=~"5.."', fast["expr"])
        self.assertIn('service="speclab"', fast["expr"])

    def test_latency_expression_uses_bucket_le_threshold_and_budget_005(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        fast = next(a for a in alerts if a["labels"].get("speed") == "fast" and a["labels"]["objective"] == "latency")
        # Budget 1 - 0.95 = 0.05, Schwelle 14.4 * 0.05
        self.assertIn('le="0.5"', fast["expr"])
        self.assertIn("http_server_requests_seconds_bucket", fast["expr"])
        self.assertIn("14.4 * 0.05", fast["expr"])

    def test_reachability_alert_present_when_metrics_exist(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        reach = [a for a in alerts if a["labels"].get("kind") == "erreichbarkeit"]
        self.assertEqual(len(reach), 1)
        self.assertIn('up{service="speclab"} == 0', reach[0]["expr"])
        self.assertEqual(reach[0]["for"], "1m")

    def test_error_threshold_alert_is_info_only(self):
        alerts = slo_rules.build_alerts(sample_cfg())
        err = [a for a in alerts if a["labels"].get("kind") == "fehlerquote"]
        self.assertEqual(len(err), 1)
        self.assertEqual(err[0]["labels"]["severity"], "info")

    def test_gateway_budget_contract_generates_threshold_alert(self):
        cfg = sample_cfg(gateway_budget_metric={"name": "gateway_budget_usage_ratio_max", "threshold": 0.8})
        alert = next(a for a in slo_rules.build_alerts(cfg) if a["labels"].get("kind") == "budget")
        self.assertEqual(alert["expr"], 'gateway_budget_usage_ratio_max{service="speclab"} >= 0.8')
        self.assertEqual(alert["for"], "5m")
        self.assertEqual(alert["labels"]["severity"], "warning")

    def test_service_without_metrics_yields_no_alerts(self):
        cfg = sample_cfg(metrics=None)
        with self.assertRaises(slo_rules.NoMetricsError):
            slo_rules.build_alerts(cfg)


class ValidationTest(unittest.TestCase):
    def test_target_must_be_between_0_and_1_exclusive(self):
        for bad in (0.0, 1.0, 1.5, -0.1):
            cfg = sample_cfg()
            cfg["objectives"]["availability"]["target"] = bad
            with self.assertRaises(ValueError, msg=str(bad)):
                slo_rules.validate(cfg)

    def test_service_name_must_be_simple_identifier(self):
        with self.assertRaises(ValueError):
            slo_rules.validate(sample_cfg(service="Speclab Dienst"))

    def test_window_must_be_28d(self):
        with self.assertRaises(ValueError):
            slo_rules.validate(sample_cfg(window="7d"))

    def test_missing_objectives_rejected(self):
        cfg = sample_cfg()
        del cfg["objectives"]
        with self.assertRaises(ValueError):
            slo_rules.validate(cfg)

    def test_valid_config_passes(self):
        slo_rules.validate(sample_cfg())


class GenerateFilesTest(unittest.TestCase):
    def test_writes_rule_file_per_service_and_skips_services_without_metrics(self):
        with tempfile.TemporaryDirectory() as tmp:
            slo_dir = Path(tmp) / "slo"
            out_dir = Path(tmp) / "rules"
            slo_dir.mkdir()
            (slo_dir / "speclab.yaml").write_text(
                "service: speclab\nwindow: 28d\nmetrics:\n"
                "  requests_total: http_server_requests_seconds_count\n"
                "  requests_bucket: http_server_requests_seconds_bucket\n"
                "  error_selector: 'status=~\"5..\"'\n"
                "objectives:\n  availability:\n    target: 0.995\n"
                "  latency:\n    target: 0.95\n    threshold_seconds: 0.5\n",
                encoding="utf-8",
            )
            (slo_dir / "pruefstand.yaml").write_text(
                "service: pruefstand\nwindow: 28d\nobjectives:\n  availability:\n    target: 0.995\n",
                encoding="utf-8",
            )
            written, warnings = slo_rules.generate(slo_dir, out_dir)
            self.assertEqual([p.name for p in written], ["slo-speclab.yml"])
            self.assertTrue(any("pruefstand" in w for w in warnings))
            text = (out_dir / "slo-speclab.yml").read_text(encoding="utf-8")
            self.assertIn("groups:", text)
            self.assertEqual(text.count("- alert:"), 6)  # 2 Ziele x 2 Burn + Erreichbarkeit + Fehlerquote
            self.assertNotIn("\t", text)

    def test_real_slo_files_produce_two_burn_alerts_per_objective(self):
        slo_dir = OBS_DIR / "slo"
        files = sorted(slo_dir.glob("*.yaml"))
        self.assertGreaterEqual(len(files), 5, "alle fuenf Golden-Path-Dienste brauchen eine slo.yaml")
        checked = 0
        for path in files:
            cfg = slo_rules.load(path)
            try:
                alerts = slo_rules.build_alerts(cfg)
            except slo_rules.NoMetricsError:
                continue
            checked += 1
            for objective in cfg["objectives"]:
                speeds = sorted(
                    a["labels"]["speed"]
                    for a in alerts
                    if a["labels"].get("kind") == "burn" and a["labels"]["objective"] == objective
                )
                self.assertEqual(speeds, ["fast", "slow"], f"{path.name}/{objective}")
        self.assertGreaterEqual(checked, 4)


if __name__ == "__main__":
    unittest.main()
