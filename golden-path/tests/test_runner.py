"""Der Standardaufruf muss den Fachablauf prüfen, nicht nur Health."""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run


class RunnerTests(unittest.TestCase):
    def test_golden_path_pins_complete_cross_repo_build_contexts(self):
        workflow = (Path(__file__).resolve().parents[2] / ".github" / "workflows" / "golden-path.yml").read_text(
            encoding="utf-8"
        )
        expected = {
            "Arnold1307/ACTOR": "0852c9df97d9cfde5b3f8e38dadbea9aabfcb026",
            "Arnold1307/company-brain": "ed219ce50bba0e6d128639addba0006df6f17c17",
            "Arnold1307/sdlc-contracts": "ca41a607cc50684fb99f66f55a3f1495927945c9",
        }
        for repository, commit in expected.items():
            self.assertIn(f"repository: {repository}", workflow)
            self.assertIn(f"ref: {commit}", workflow)

    def test_speclab_compose_enables_otlp_traces_for_golden_path(self):
        compose = (Path(__file__).resolve().parents[1] / "compose.yml").read_text(encoding="utf-8")
        speclab = re.search(r"(?ms)^  speclab:\s*\n(.*?)(?=^  [a-z0-9_-]+:\s*$|\Z)", compose)
        self.assertIsNotNone(speclab, "Compose must define the speclab service")
        self.assertRegex(
            speclab.group(1),
            r'(?m)^\s+SPECLAB_OTLP_TRACES_ENABLED:\s*"true"\s*$',
        )

    def test_environment_file_values_are_overridden_by_process_environment(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, ".env").write_text(
                "SPECLAB_HEALTH_URL='http://localhost:8081'\n",
                encoding="utf-8",
            )
            with mock.patch.object(run, "ROOT", Path(directory)), mock.patch.dict(os.environ, {}, clear=True):
                self.assertEqual(run._env("SPECLAB_HEALTH_URL", "http://localhost:8085"),
                                 "http://localhost:8081")
            with mock.patch.object(run, "ROOT", Path(directory)), mock.patch.dict(
                os.environ, {"SPECLAB_HEALTH_URL": "http://localhost:8085"}
            ):
                self.assertEqual(run._env("SPECLAB_HEALTH_URL", "http://localhost:8080"),
                                 "http://localhost:8085")

    def test_environment_file_in_workspace_root_is_loaded(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            runner_root = workspace / "sdlc-plattform" / "golden-path"
            runner_root.mkdir(parents=True)
            (workspace / ".env").write_text(
                "SPECLAB_HEALTH_URL=http://localhost:8085\n",
                encoding="utf-8",
            )
            with mock.patch.object(run, "ROOT", runner_root), mock.patch.dict(os.environ, {}, clear=True):
                self.assertEqual(run._env("SPECLAB_HEALTH_URL", "http://localhost:8081"),
                                 "http://localhost:8085")

    def test_workspace_local_environment_file_is_loaded(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            runner_root = workspace / "sdlc-plattform" / "golden-path"
            runner_root.mkdir(parents=True)
            (workspace / ".env.local").write_text(
                "SPECLAB_HEALTH_URL=http://localhost:8085\n",
                encoding="utf-8",
            )
            (workspace / ".env").write_text(
                "SPECLAB_HEALTH_URL=http://localhost:8081\n",
                encoding="utf-8",
            )
            with mock.patch.object(run, "ROOT", runner_root), mock.patch.dict(os.environ, {}, clear=True):
                self.assertEqual(run._env("SPECLAB_HEALTH_URL", "http://localhost:8081"),
                                 "http://localhost:8085")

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
