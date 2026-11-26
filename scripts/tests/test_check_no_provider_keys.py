"""Tests fuer scripts/check-no-provider-keys.sh (WS-03 T14 / AK-5)."""
from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check-no-provider-keys.sh"


def _find_bash() -> str | None:
    for candidate in ("C:/Program Files/Git/bin/bash.exe", shutil.which("bash")):
        if candidate and Path(candidate).is_file():
            return candidate
    return None


class CheckNoProviderKeysTest(unittest.TestCase):
    def setUp(self) -> None:
        self.bash = _find_bash()
        if not self.bash:
            self.skipTest("bash not available")

    def _run(self, workspace: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [self.bash, str(SCRIPT), str(workspace)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_clean_consumers_with_keys_only_in_company_mcp_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            (ws / "company-mcp").mkdir()
            (ws / "company-mcp" / "application.yml").write_text(
                "api-key: ${OPENAI_API_KEY}\n", encoding="utf-8"
            )
            (ws / "SpecLab").mkdir()
            (ws / "SpecLab" / "application.yml").write_text(
                "token: ${SPECLAB_AI_GATEWAY_TOKEN}\n", encoding="utf-8"
            )
            res = self._run(ws)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("OK:", res.stdout)

    def test_provider_key_in_consumer_fails_and_reports_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            (ws / "ACTOR").mkdir()
            (ws / "ACTOR" / "docker-compose.yml").write_text(
                "ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY:-}\n", encoding="utf-8"
            )
            res = self._run(ws)
            self.assertEqual(res.returncode, 1)
            self.assertIn("ACTOR/docker-compose.yml", res.stdout)
            self.assertIn("ANTHROPIC_API_KEY", res.stdout)

    def test_opt_in_live_test_config_under_src_test_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            test_res = ws / "ai-learning" / "backend" / "src" / "test" / "resources"
            test_res.mkdir(parents=True)
            (test_res / "application.yml").write_text(
                "api-key: ${OPENAI_API_KEY:kein-key-gesetzt}\n", encoding="utf-8"
            )
            res = self._run(ws)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            self.assertIn("OK:", res.stdout)
