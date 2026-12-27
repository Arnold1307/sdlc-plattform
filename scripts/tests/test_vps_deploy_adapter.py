import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ADAPTER = ROOT / "deploy" / "vps" / "deploy-release.sh"
BASH = r"C:\Program Files\Git\bin\bash.exe"


class VpsDeployAdapterTest(unittest.TestCase):
    def run_adapter(self, args, env=None):
        settings = os.environ.copy()
        if env:
            settings.update(env)
        return subprocess.run(
            [BASH, str(ADAPTER), *args],
            capture_output=True,
            text=True,
            timeout=30,
            env=settings,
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

    def runtime(self, directory):
        root = Path(directory)
        docker_log = root / "docker.log"
        curl_log = root / "curl.log"
        up_count = root / "up-count"
        bash_env = root / "mock-commands.sh"
        bash_env.write_text(
            """#!/usr/bin/env bash
docker() {
  printf '%s|%s\\n' "$*" "${SPECLAB_BACKEND_IMAGE:-}" >> "$DOCKER_LOG"
  if [[ " $* " == *" up "* ]]; then
    count="$(cat "$DOCKER_UP_COUNT" 2>/dev/null || printf 0)"
    count=$((count + 1))
    printf '%s' "$count" > "$DOCKER_UP_COUNT"
    if (( count <= ${DOCKER_FAIL_UP_COUNT:-0} )); then return 1; fi
  fi
  return 0
}
curl() {
  printf '%s|%s\\n' "${SPECLAB_BACKEND_IMAGE:-}" "$*" >> "$CURL_LOG"
  if [[ -n "${CURL_FAIL_IMAGE_DIGEST:-}" &&
        "${SPECLAB_BACKEND_IMAGE:-}" == *"@sha256:${CURL_FAIL_IMAGE_DIGEST}" ]]; then
    return 22
  fi
  return 0
}
sleep() { return 0; }
""",
            encoding="utf-8",
        )
        bash_env.chmod(0o600)
        bash_env_posix = f"/{str(bash_env)[0].lower()}{str(bash_env)[2:].replace(chr(92), '/')}"
        return {
            "BASH_ENV": bash_env_posix,
            "DOCKER_LOG": str(docker_log),
            "CURL_LOG": str(curl_log),
            "DOCKER_UP_COUNT": str(up_count),
        }

    def env_file(self, directory):
        path = Path(directory) / "prod.env"
        path.write_text("PUBLIC_IP=203.0.113.10\n", encoding="utf-8")
        return path

    def deploy_args(self, env_path, digest="a" * 64, state_path=None):
        args = ["deploy", "--env-file", str(env_path)]
        if state_path:
            args.extend(["--state-file", str(state_path)])
        return [*args, *self.image_args(digest)]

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

    def test_state_file_cannot_overwrite_env_file(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            args = [
                "deploy",
                "--env-file", str(env_path),
                "--state-file", str(env_path),
                *self.image_args(),
            ]

            result = self.run_adapter(args)

            self.assertEqual(result.returncode, 2)
            self.assertIn("darf nicht auf die Env-Datei zeigen", result.stderr)

    def test_corrupt_state_is_rejected_before_compose(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            state_path = Path(directory) / "images.state"
            state_path.write_text("active.speclab-backend=not-an-image\n", encoding="utf-8")
            runtime = self.runtime(directory)

            result = self.run_adapter(
                self.deploy_args(env_path, state_path=state_path),
                runtime,
            )

            self.assertEqual(result.returncode, 2)
            self.assertIn("Image-Statusdatei", result.stderr)
            self.assertFalse(Path(runtime["DOCKER_LOG"]).exists())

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

    def test_successful_deploy_records_active_digests_and_checks_all_apps(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            state_path = Path(directory) / "images.state"
            runtime = self.runtime(directory)

            result = self.run_adapter(self.deploy_args(env_path, state_path=state_path), runtime)

            self.assertEqual(result.returncode, 0, result.stderr)
            state = state_path.read_text(encoding="utf-8")
            self.assertIn(f"active.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'a' * 64}", state)
            self.assertNotIn("previous.", state)
            checked = Path(runtime["CURL_LOG"]).read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(checked), 4)
            self.assertIn("https://203.0.113.10/", checked[0])
            self.assertTrue(any("https://203.0.113.10:8444/actuator/health" in line for line in checked))
            self.assertTrue(any("https://203.0.113.10:8445/" in line for line in checked))
            self.assertTrue(any("https://203.0.113.10:8446/actuator/health" in line for line in checked))

    def test_failed_deploy_restores_saved_digest_set(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            state_path = Path(directory) / "images.state"
            runtime = self.runtime(directory)
            initial = self.run_adapter(self.deploy_args(env_path, state_path=state_path), runtime)
            self.assertEqual(initial.returncode, 0, initial.stderr)

            failed = self.run_adapter(
                self.deploy_args(env_path, digest="b" * 64, state_path=state_path),
                {**runtime, "CURL_FAIL_IMAGE_DIGEST": "b" * 64},
            )

            self.assertEqual(failed.returncode, 1)
            self.assertIn("Voriger Digest-Satz ist wiederhergestellt und gesund", failed.stderr)
            state = state_path.read_text(encoding="utf-8")
            self.assertIn(f"active.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'a' * 64}", state)
            self.assertNotIn("previous.", state)
            docker_calls = Path(runtime["DOCKER_LOG"]).read_text(encoding="utf-8").splitlines()
            self.assertTrue(any(f"@sha256:{'b' * 64}" in call for call in docker_calls))
            self.assertGreaterEqual(sum(f"@sha256:{'a' * 64}" in call and " up " in call for call in docker_calls), 2)

    def test_explicit_rollback_uses_and_swaps_persisted_digests(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            state_path = Path(directory) / "images.state"
            runtime = self.runtime(directory)
            for digest in ("a" * 64, "b" * 64):
                result = self.run_adapter(self.deploy_args(env_path, digest, state_path), runtime)
                self.assertEqual(result.returncode, 0, result.stderr)

            result = self.run_adapter(
                ["rollback", "--env-file", str(env_path), "--state-file", str(state_path)],
                runtime,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            state = state_path.read_text(encoding="utf-8")
            self.assertIn(f"active.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'a' * 64}", state)
            self.assertIn(f"previous.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'b' * 64}", state)

    def test_failed_explicit_rollback_restores_current_release_and_keeps_state(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            state_path = Path(directory) / "images.state"
            runtime = self.runtime(directory)
            for digest in ("a" * 64, "b" * 64):
                result = self.run_adapter(self.deploy_args(env_path, digest, state_path), runtime)
                self.assertEqual(result.returncode, 0, result.stderr)

            failed = self.run_adapter(
                ["rollback", "--env-file", str(env_path), "--state-file", str(state_path)],
                {**runtime, "CURL_FAIL_IMAGE_DIGEST": "a" * 64},
            )

            self.assertEqual(failed.returncode, 1)
            self.assertIn("Bisher aktiver Digest-Satz ist wiederhergestellt und gesund", failed.stderr)
            state = state_path.read_text(encoding="utf-8")
            self.assertIn(f"active.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'b' * 64}", state)
            self.assertIn(f"previous.speclab-backend=ghcr.io/arnold1307/speclab-backend@sha256:{'a' * 64}", state)

    def test_rollback_without_previous_release_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = self.env_file(directory)
            runtime = self.runtime(directory)

            result = self.run_adapter(["rollback", "--env-file", str(env_path)], runtime)

            self.assertEqual(result.returncode, 2)
            self.assertIn("Kein vorheriger erfolgreicher Digest-Satz", result.stderr)
            self.assertFalse(Path(runtime["DOCKER_LOG"]).exists())


if __name__ == "__main__":
    unittest.main()
