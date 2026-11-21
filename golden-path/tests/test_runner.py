"""Der Standardaufruf muss den Fachablauf prüfen, nicht nur Health."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run


class RunnerTests(unittest.TestCase):
    def test_default_run_fails_when_the_spec_workflow_is_unavailable(self):
        with tempfile.TemporaryDirectory() as directory:
            with mock.patch.object(run, "OUT_DIR", Path(directory)), \
                 mock.patch.object(run, "_get_json", return_value=(200, {})), \
                 mock.patch("steps.speclab.create_approve_export", side_effect=RuntimeError("Spec-Freigabe nicht erreichbar")):
                code = run.main([])
            protocol = json.loads((Path(directory) / "latest-lauf.json").read_text(encoding="utf-8"))
            self.assertEqual(code, 1)
            self.assertTrue(any(step["status"] == "failed" for step in protocol["steps"]))
            self.assertFalse(any(step["step"] == "pending.further" for step in protocol["steps"]))

    def test_explicit_health_only_run_does_not_claim_workflow_completion(self):
        with tempfile.TemporaryDirectory() as directory:
            with mock.patch.object(run, "OUT_DIR", Path(directory)), \
                 mock.patch.object(run, "_get_json", return_value=(200, {})):
                self.assertEqual(run.main(["--check-only"]), 0)
            protocol = json.loads((Path(directory) / "latest-lauf.json").read_text(encoding="utf-8"))
            self.assertEqual(
                [step["step"] for step in protocol["steps"]],
                ["health.speclab", "health.actor", "health.company-brain"],
            )

    def test_trace_abnahme_requires_the_pruefstand_service(self):
        payload = {"batches": [
            {"resource": {"attributes": [{"key": "service.name", "value": {"stringValue": name}}]}}
            for name in ("speclab", "actor", "open-brain")
        ]}
        results = []
        with mock.patch("steps.trace.fetch_trace", return_value=payload), mock.patch("time.sleep"):
            self.assertFalse(run._append_trace_check(results, tempo_url="http://tempo", trace_id="a" * 32))
        self.assertIn("pruefstand", results[0]["detail"]["missing"])


if __name__ == "__main__":
    unittest.main()
