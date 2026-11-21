"""Unit tests for Tempo service matching (T9)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps.trace import (  # noqa: E402
    check_trace,
    collect_service_names,
    match_expected_services,
)


class TraceMatchTests(unittest.TestCase):
    def test_similarly_named_services_do_not_prove_the_expected_services(self) -> None:
        result = match_expected_services(
            {"not-speclab", "actor-old", "company-brain-test", "fakepruefstand", "pipeline-monitor"}
        )
        self.assertFalse(result["ok"])
        self.assertEqual(result["missing"], ["speclab", "actor", "company-brain", "pruefstand"])

    def test_collect_service_names_from_batches(self) -> None:
        payload = {
            "batches": [
                {
                    "resource": {
                        "attributes": [
                            {"key": "service.name", "value": {"stringValue": "speclab"}},
                        ]
                    },
                    "scopeSpans": [],
                },
                {
                    "resource": {
                        "attributes": [
                            {"key": "service.name", "value": {"stringValue": "actor"}},
                        ]
                    },
                    "scopeSpans": [],
                },
            ]
        }
        names = collect_service_names(payload)
        self.assertEqual(names, {"speclab", "actor"})

    def test_match_expected_allows_pipeline_and_open_brain_aliases(self) -> None:
        aliased = match_expected_services({"speclab", "actor", "open-brain", "pipeline"})
        self.assertEqual(aliased["matched"]["company-brain"], "open-brain")
        self.assertEqual(aliased["matched"]["pruefstand"], "pipeline")
        self.assertTrue(aliased["ok"])

        result = match_expected_services({"speclab", "actor", "company-brain"})
        self.assertEqual(result["matched"]["speclab"], "speclab")
        self.assertEqual(result["matched"]["actor"], "actor")
        self.assertEqual(result["matched"]["company-brain"], "company-brain")
        # pruefstand bleibt missing, bis check_trace es optional macht
        self.assertEqual(result["missing"], ["pruefstand"])
        self.assertFalse(result["ok"])

    def test_check_trace_pruefstand_optional(self) -> None:
        payload = {
            "batches": [
                {
                    "resource": {
                        "attributes": [
                            {"key": "service.name", "value": {"stringValue": "speclab"}},
                        ]
                    }
                },
                {
                    "resource": {
                        "attributes": [
                            {"key": "service.name", "value": {"stringValue": "actor"}},
                        ]
                    }
                },
                {
                    "resource": {
                        "attributes": [
                            {"key": "service.name", "value": {"stringValue": "open-brain"}},
                        ]
                    }
                },
            ]
        }
        with mock.patch("steps.trace.fetch_trace", return_value=payload):
            checked = check_trace(
                tempo_url="http://localhost:3200",
                trace_id="a" * 32,
                require_pruefstand=False,
                attempts=1,
                delay_seconds=0,
            )
        self.assertTrue(checked["ok"])
        self.assertEqual(checked["missing"], [])
        self.assertTrue(checked.get("pruefstand_optional"))


if __name__ == "__main__":
    unittest.main()
