import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ADAPTER = ROOT / "deploy" / "vps" / "deploy-release.sh"
BASH = r"C:\Program Files\Git\bin\bash.exe"


class VpsDeployAdapterTest(unittest.TestCase):
    def run_adapter(self, args):
        return subprocess.run(
            [BASH, str(ADAPTER), *args],
            capture_output=True,
            text=True,
            timeout=10,
        )

    def image_args(self, digest="a" * 64):
        refs = (
            ("--speclab-backend", "speclab-backend"),
            ("--speclab-frontend", "speclab-frontend"),
            ("--brain", "company-brain"),
            ("--mcp-backend", "company-mcp-backend"),
            ("--mcp-frontend", "company-mcp-frontend"),
            ("--lodestar", "lodestar"),
        )
        args = []
        for flag, service in refs:
            args.extend([flag, f"ghcr.io/arnold1307/{service}@sha256:{digest}"])
        return args

    def test_usage_is_fail_closed(self):
        result = self.run_adapter([])
        self.assertEqual(result.returncode, 2)
        self.assertIn("Nutzung:", result.stderr)

    def test_missing_env_file_is_rejected(self):
        result = self.run_adapter(
            ["deploy", "--env-file", "C:/missing/prod.env", *self.image_args()]
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("Env-Datei fehlt", result.stderr)

    def test_missing_service_image_is_rejected(self):
        with tempfile.NamedTemporaryFile("w", suffix=".env", delete=False) as env:
            env.write("PUBLIC_IP=203.0.113.10\n")
            env_path = env.name
        try:
            args = self.image_args()
            args = args[:-2]
            result = self.run_adapter(
                ["deploy", "--env-file", env_path, *args]
            )
        finally:
            os.unlink(env_path)
        self.assertEqual(result.returncode, 2)
        self.assertIn("lodestar", result.stderr)

    def test_tag_reference_is_rejected(self):
        with tempfile.NamedTemporaryFile("w", suffix=".env", delete=False) as env:
            env.write("PUBLIC_IP=203.0.113.10\n")
            env_path = env.name
        try:
            args = self.image_args()
            args[1] = "ghcr.io/arnold1307/speclab-backend:v1"
            result = self.run_adapter(
                ["deploy", "--env-file", env_path, *args]
            )
        finally:
            os.unlink(env_path)
        self.assertEqual(result.returncode, 2)
        self.assertIn("speclab-backend", result.stderr)


if __name__ == "__main__":
    unittest.main()
