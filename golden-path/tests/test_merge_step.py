"""Schritt 6 muss auf einem frischen Rechner laufen, auf dem keine Git-Identität eingerichtet ist."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from steps.merge import merge_feature_to_main  # noqa: E402


def _git(repo: Path, *args: str) -> None:
    identity = ["-c", "user.name=Test", "-c", "user.email=test@example.invalid"]
    subprocess.run(["git", *identity, *args], cwd=repo, check=True, capture_output=True)


class MergeStepTest(unittest.TestCase):
    def test_merge_braucht_keine_git_identitaet(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            repo = Path(tmp) / "repo"
            repo.mkdir()
            _git(repo, "init", "-q", "-b", "main")
            _git(repo, "commit", "-q", "--allow-empty", "-m", "start")
            _git(repo, "checkout", "-q", "-b", "feature/passwd-reset")
            _git(repo, "commit", "-q", "--allow-empty", "-m", "feature")

            config = Path(tmp) / "gitconfig"
            config.write_text("[user]\n\tuseConfigOnly = true\n", encoding="utf-8")
            env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "EMAIL"))}
            env |= {"GIT_CONFIG_GLOBAL": str(config), "GIT_CONFIG_NOSYSTEM": "1"}
            with mock.patch.dict(os.environ, env, clear=True):
                shas = merge_feature_to_main(repo)

        self.assertNotEqual(shas["merge_sha"], shas["base_sha"])


if __name__ == "__main__":
    unittest.main()
