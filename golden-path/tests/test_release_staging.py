"""Schritt 8 mit GOLDEN_PATH_RELEASE_MODE=staging sendet release.deployed an den Ereignis-Endpunkt (WS-22 T5).

Ein lokaler Fake-HTTP-Server (127.0.0.1, Port frei) nimmt den Aufruf entgegen. Ohne Modus bleibt die
Simulation mit der Ausgabe "(simulated)" und es gibt keinen Aufruf.
"""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import run  # noqa: E402
from steps.protocol import validate_lauf  # noqa: E402

TOKEN = "fake-service-token-for-tests"
PAT = "fake-pat-for-tests"
TENANT = "a1a1a1a1-0000-4000-8000-000000000001"
DIGEST = "sha256:" + "a3f1c2d4e5b6a7980c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b"
BASE_SHA = "3a7d1e0f5b2c4d6e8f9a0b1c2d3e4f5a6b7c8d9e"
MERGE_SHA = "9f2c4a1b7e3d5f60a1b2c3d4e5f60718293a4b5c"
EVIDENCE_PATH = "/api/v1/evidence/releases/v1.4.0"
SPEC_META = {"ref": "SPEC-GP-PASSWD", "version": 1, "checksum": "sha256:" + "c" * 64}
WIKI_RESULT = {
    "base_sha": BASE_SHA,
    "merge_sha": MERGE_SHA,
    "workdir": "out/fake-workdir",
    "spec_meta": SPEC_META,
    "wiki": {
        "spec_ref": SPEC_META,
        "http_status": 200,
        "project_id": "p-1",
        "path": "passwd_reset.md",
        "sha": MERGE_SHA,
        "changedSince": True,
        "event_id": None,
        "receipt": None,
    },
}


# Minimaler sdlc-evidence/v1-Nachweis, der AK-1 erfuellt (der Nachweis-Schritt laeuft im Modus staging mit).
EVIDENCE_DOC = {
    "schema_version": "sdlc-evidence/v1",
    "status": "complete",
    "release": {"id": "v1.4.0", "revision": 1},
    "specs": [{
        "ref": "SPEC-GP-PASSWD",
        "version": 1,
        "checksum": SPEC_META["checksum"],
        "approvals": [{"gate": 1, "by": "alice", "at": "2026-11-10T07:00:00Z"}],
        "criteria": [{"id": f"AK-{i}", "text": "x", "evidence": ["test"]} for i in (1, 2, 3)],
    }],
    "changes": [{
        "task_ref": "task-passwd-1",
        "spec_refs": ["SPEC-GP-PASSWD"],
        "commits": [MERGE_SHA],
        "merge": {"commit": MERGE_SHA, "human_approval": {"by": "alice", "at": "2026-11-12T09:00:00Z"}},
        "review_report": {"hash": "sha256:" + "d" * 64, "findings": {"critical": 0, "high": 0, "medium": 1, "low": 0}, "criterion_coverage": []},
        "review_feedback": [{"id": "fb-1", "decision": "accepted", "by": "bob"}],
    }],
    "ai_usage": [{"spec_ref": "SPEC-GP-PASSWD", "cost_eur": 0.0423}],
    "knowledge": [{"page": "passwd_reset.md", "revision": MERGE_SHA}],
    "gaps": [],
    "integrity": {"hash_algorithm": "sha256", "hash": "sha256:" + "e" * 64, "previous_hash": None},
}


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802 - Name aus http.server
        self._handle("GET")

    def do_POST(self) -> None:  # noqa: N802 - Name aus http.server
        self._handle("POST")

    def _handle(self, method: str) -> None:
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length) if length else b""
        body = json.loads(raw.decode("utf-8")) if raw else None
        # HTTP-Header sind case-insensitiv; urllib schreibt die Namen um, daher Kleinbuchstaben.
        headers = {name.lower(): value for name, value in self.headers.items()}
        self.server.seen.append({"method": method, "path": self.path, "headers": headers, "body": body})
        if self.path.startswith("/api/v1/evidence/"):
            status, reply = self.server.evidence_reply(method, self.path)
        else:
            status, reply = self.server.reply(body)
        data = json.dumps(reply).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *_args) -> None:  # Testausgabe still halten
        return


class FakeCompanyMcp:
    """Antwortet wie der Ereignis-Endpunkt: 201 accepted (Standard), andere Antworten per reply=."""

    def __init__(self) -> None:
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.server.seen = []
        self.server.reply = self._accepted
        self.server.evidence_reply = self._evidence_accepted
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}/api/v1/events"
        self._thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @staticmethod
    def _evidence_accepted(method: str, path: str) -> tuple[int, dict]:
        """Schritt 8 Nachweis (WS-06 T10): Build 201, Abruf 200 mit einem AK-1-konformen Nachweis."""
        if method == "POST" and path == f"{EVIDENCE_PATH}:build":
            return 201, EVIDENCE_DOC
        if method == "GET" and path == EVIDENCE_PATH:
            return 200, EVIDENCE_DOC
        return 404, {"status": "not_found", "message": path}

    @staticmethod
    def _accepted(body: dict) -> tuple[int, dict]:
        return 201, {
            "event_id": body["event_id"],
            "receiver": "company-mcp",
            "status": "accepted",
            "received_at": "2026-11-13T18:20:00Z",
        }

    @property
    def seen(self) -> list[dict]:
        return self.server.seen

    def __enter__(self) -> "FakeCompanyMcp":
        self._thread.start()
        return self

    def __exit__(self, *_exc) -> None:
        self.server.shutdown()
        self.server.server_close()


def _staging_env(url: str, **overrides: str) -> dict[str, str]:
    env = {
        "GOLDEN_PATH_RELEASE_MODE": "staging",
        "COMPANY_MCP_EVENTS_URL": url,
        "COMPANY_MCP_SERVICE_TOKEN": TOKEN,
        "COMPANY_MCP_TENANT_ID": TENANT,
        "GOLDEN_PATH_IMAGE_DIGEST": DIGEST,
        "GOLDEN_PATH_RELEASE_ID": "v1.4.0",
        "GOLDEN_PATH_COMPANY_MCP_TOKEN": PAT,
    }
    env.update(overrides)
    return env


class ReleaseStagingTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.out_dir = Path(self._tmp.name)
        self._patches = [
            mock.patch.object(run, "OUT_DIR", self.out_dir),
            mock.patch.object(run, "_get_json", return_value=(200, {})),
            mock.patch("steps.wiki.run_steps_6_to_7", return_value=WIKI_RESULT),
        ]
        for patch in self._patches:
            patch.start()

    def tearDown(self) -> None:
        for patch in self._patches:
            patch.stop()
        self._tmp.cleanup()

    def _run(self, env: dict[str, str], argv: list[str] | None = None) -> tuple[int, str]:
        # Golden-Path-Variablen der Entwicklerumgebung entfernen, Systemvariablen (z. B. SYSTEMROOT für
        # den TLS-Kontext von urllib unter Windows) bleiben. Der Test setzt nur, was er braucht.
        base = {k: v for k, v in os.environ.items() if not k.startswith(("GOLDEN_PATH_", "COMPANY_MCP_"))}
        base.update(env)
        buffer = io.StringIO()
        with mock.patch.dict(os.environ, base, clear=True):
            with redirect_stdout(buffer):
                code = run.main(argv or ["--steps-6-7", "--steps-8"])
        return code, buffer.getvalue()

    def _latest_release_step(self) -> dict:
        protocol = json.loads((self.out_dir / "latest-lauf.json").read_text(encoding="utf-8"))
        return next(step for step in protocol["steps"] if step["step"] == "release.deployed")

    def test_default_mode_stays_simulated_and_sends_nothing(self):
        with FakeCompanyMcp() as fake:
            env = _staging_env(fake.url)
            env.pop("GOLDEN_PATH_RELEASE_MODE")
            code, out = self._run(env)
        # Ohne Modus gelten die Standard-Variablen trotzdem; der Lauf darf sie nicht nutzen.
        self.assertEqual(code, 0)
        self.assertEqual(fake.seen, [])
        self.assertIn("release.deployed: accepted (simulated)", out)
        step = self._latest_release_step()
        self.assertTrue(step["detail"]["simulated"])

    def test_staging_mode_posts_envelope_with_token_and_tenant_header(self):
        with FakeCompanyMcp() as fake:
            code, out = self._run(_staging_env(fake.url))
        self.assertEqual(code, 0)
        self.assertNotIn("simulated", out)
        self.assertIn("release.deployed: accepted", out)
        events = [r for r in fake.seen if r["path"] == "/api/v1/events"]
        self.assertEqual(len(events), 1)

        request = events[0]
        self.assertEqual(request["path"], "/api/v1/events")
        self.assertEqual(request["headers"].get("x-company-mcp-token"), TOKEN)
        self.assertEqual(request["headers"].get("x-sdlc-tenant-id"), TENANT)

        body = request["body"]
        self.assertEqual(body["event_type"], "release.deployed")
        self.assertEqual(body["source"]["system"], "golden-path")
        self.assertEqual(
            body["payload"],
            {
                "release_id": "v1.4.0",
                "environment": "staging",
                "commit_range": {"from": BASE_SHA, "to": MERGE_SHA},
                "image_digest": DIGEST,
                "merged_tasks": [],
            },
        )

    def test_staging_step_is_recorded_as_accepted_and_protocol_validates(self):
        with FakeCompanyMcp() as fake:
            code, _ = self._run(_staging_env(fake.url))
        self.assertEqual(code, 0)
        step = self._latest_release_step()
        self.assertEqual(step["status"], "accepted")
        self.assertEqual(step["http_status"], 201)
        self.assertEqual(step["receipt"]["status"], "accepted")
        self.assertNotIn("simulated", step["detail"])
        protocol = json.loads((self.out_dir / "latest-lauf.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_lauf(protocol), [])

    def test_duplicate_receipt_counts_as_accepted(self):
        with FakeCompanyMcp() as fake:
            fake.server.reply = lambda body: (200, {"event_id": body["event_id"], "receiver": "company-mcp", "status": "duplicate", "received_at": "2026-11-13T18:20:00Z"})
            code, _ = self._run(_staging_env(fake.url))
        self.assertEqual(code, 0)
        self.assertEqual(self._latest_release_step()["status"], "accepted")

    def test_rejected_receipt_fails_the_step_and_the_run(self):
        with FakeCompanyMcp() as fake:
            fake.server.reply = lambda body: (401, {"status": "rejected", "reason": "UNAUTHORIZED", "message": "Dienst-Token fehlt oder ist ungültig."})
            code, out = self._run(_staging_env(fake.url))
        self.assertEqual(code, 1)
        self.assertNotIn("release.deployed: accepted", out)
        step = self._latest_release_step()
        self.assertEqual(step["status"], "failed")
        self.assertEqual(step["http_status"], 401)

    def test_missing_token_fails_without_any_request(self):
        with FakeCompanyMcp() as fake:
            env = _staging_env(fake.url, COMPANY_MCP_SERVICE_TOKEN="")
            code, _ = self._run(env)
        self.assertEqual(code, 1)
        self.assertEqual(fake.seen, [])
        step = self._latest_release_step()
        self.assertEqual(step["status"], "failed")
        self.assertIn("COMPANY_MCP_SERVICE_TOKEN", step["detail"])

    def test_missing_image_digest_fails_without_any_request(self):
        with FakeCompanyMcp() as fake:
            env = _staging_env(fake.url)
            env.pop("GOLDEN_PATH_IMAGE_DIGEST")
            code, _ = self._run(env)
        self.assertEqual(code, 1)
        self.assertEqual(fake.seen, [])
        self.assertIn("GOLDEN_PATH_IMAGE_DIGEST", self._latest_release_step()["detail"])

    def test_unknown_mode_is_rejected_without_any_request(self):
        with FakeCompanyMcp() as fake:
            code, _ = self._run(_staging_env(fake.url, GOLDEN_PATH_RELEASE_MODE="live"))
        self.assertEqual(code, 1)
        self.assertEqual(fake.seen, [])


if __name__ == "__main__":
    unittest.main()
