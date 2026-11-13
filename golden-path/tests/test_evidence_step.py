"""Schritt 8 (Nachweis, WS-06 T10): Nachweis bauen, abrufen und gegen AK-1 pruefen.

Ein lokaler Fake-HTTP-Server (127.0.0.1, Port frei) spielt company-mcp. Im Modus staging gibt es
genau einen Build (POST :build) und einen Abruf (GET), beide mit Bearer-PAT. Im Modus simulated
gibt es keinen Aufruf; das Protokoll vermerkt "übersprungen (simuliert)".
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

PAT = "fake-pat-for-tests"
SERVICE_TOKEN = "fake-service-token-for-tests"
TENANT = "a1a1a1a1-0000-4000-8000-000000000001"
DIGEST = "sha256:" + "a3" * 32
BASE_SHA = "3a7d1e0f5b2c4d6e8f9a0b1c2d3e4f5a6b7c8d9e"
MERGE_SHA = "9f2c4a1b7e3d5f60a1b2c3d4e5f60718293a4b5c"
RELEASE_ID = "v1.4.0"
EVIDENCE_PATH = f"/api/v1/evidence/releases/{RELEASE_ID}"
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


def _change(task_ref: str, merge_sha: str, *, report: bool = True) -> dict:
    return {
        "task_ref": task_ref,
        "spec_refs": ["SPEC-GP-PASSWD"],
        "commits": [merge_sha],
        "merge": {
            "commit": merge_sha,
            "human_approval": {"by": "alice", "at": "2026-11-12T09:00:00Z"},
        },
        "review_report": (
            {
                "hash": "sha256:" + "d" * 64,
                "findings": {"critical": 0, "high": 0, "medium": 1, "low": 0},
                "criterion_coverage": [{"criterion_id": "AK-1", "status": "covered"}],
            }
            if report
            else None
        ),
        "review_feedback": [{"id": "fb-1", "decision": "accepted", "by": "bob"}],
    }


def build_document(**overrides) -> dict:
    """Vollstaendiger sdlc-evidence/v1-Nachweis fuer die Demo-Spec (Feldnamen wie im Builder)."""
    doc = {
        "schema_version": "sdlc-evidence/v1",
        "status": "complete",
        "release": {
            "id": RELEASE_ID,
            "built_at": "2026-11-13T18:30:00Z",
            "built_by": "alice",
            "environment": "staging",
            "commit_range": {"from": BASE_SHA, "to": MERGE_SHA},
            "revision": 1,
        },
        "specs": [
            {
                "ref": "SPEC-GP-PASSWD",
                "version": 1,
                "checksum": "sha256:" + "c" * 64,
                "approvals": [{"gate": 1, "by": "alice", "at": "2026-11-10T07:00:00Z"}],
                "criteria": [
                    {"id": cid, "text": f"Kriterium {cid}", "evidence": [f"test:{cid}"]}
                    for cid in ("AK-1", "AK-2", "AK-3")
                ],
            }
        ],
        "changes": [_change("task-passwd-1", MERGE_SHA)],
        "ai_usage": [
            {
                "event_id": "5b1e2c3d-4f50-4a6b-8c7d-9e0f1a2b3c4d",
                "spec_ref": "SPEC-GP-PASSWD",
                "task_ref": "task-passwd-1",
                "service": "gateway",
                "model": "claude-haiku-5-5",
                "model_version": "2026-06",
                "data_class": "intern",
                "cost_eur": 0.0423,
                "occurred_at": "2026-11-11T10:00:00Z",
            }
        ],
        "knowledge": [{"page": "passwd_reset.md", "revision": MERGE_SHA}],
        "gaps": [],
        "integrity": {"hash_algorithm": "sha256", "hash": "sha256:" + "e" * 64, "previous_hash": None},
    }
    doc.update(overrides)
    return doc


class _Handler(BaseHTTPRequestHandler):
    def _handle(self, method: str) -> None:
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length) if length else b""
        body = json.loads(raw.decode("utf-8")) if raw else None
        # HTTP-Header sind case-insensitiv; urllib schreibt die Namen um, daher Kleinbuchstaben.
        headers = {name.lower(): value for name, value in self.headers.items()}
        self.server.seen.append({"method": method, "path": self.path, "headers": headers, "body": body})
        status, reply = self.server.reply(method, self.path, body)
        data = json.dumps(reply).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:  # noqa: N802 - Name aus http.server
        self._handle("GET")

    def do_POST(self) -> None:  # noqa: N802 - Name aus http.server
        self._handle("POST")

    def log_message(self, *_args) -> None:  # Testausgabe still halten
        return


class FakeCompanyMcp:
    """Antwortet wie company-mcp: Ereignisse 201, Nachweis-Build 201, Abruf 200 mit self.document."""

    def __init__(self, document: dict) -> None:
        self.document = document
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.server.seen = []
        self.server.reply = self._default_reply
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}/api/v1/events"
        self._thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    def _default_reply(self, method: str, path: str, body):
        if method == "POST" and path == "/api/v1/events":
            return 201, {
                "event_id": body["event_id"],
                "receiver": "company-mcp",
                "status": "accepted",
                "received_at": "2026-11-13T18:20:00Z",
            }
        if method == "POST" and path == f"{EVIDENCE_PATH}:build":
            return 201, self.document
        if method == "GET" and path == EVIDENCE_PATH:
            return 200, self.document
        return 404, {"status": "not_found", "message": f"unbekannter Pfad {path}"}

    @property
    def seen(self) -> list[dict]:
        return self.server.seen

    def evidence_calls(self) -> list[dict]:
        return [r for r in self.seen if r["path"].startswith("/api/v1/evidence/")]

    def __enter__(self) -> "FakeCompanyMcp":
        self._thread.start()
        return self

    def __exit__(self, *_exc) -> None:
        self.server.shutdown()
        self.server.server_close()


def _env(url: str, mode: str = "staging", **overrides: str) -> dict[str, str]:
    env = {
        "GOLDEN_PATH_RELEASE_MODE": mode,
        "COMPANY_MCP_EVENTS_URL": url,
        "COMPANY_MCP_SERVICE_TOKEN": SERVICE_TOKEN,
        "COMPANY_MCP_TENANT_ID": TENANT,
        "GOLDEN_PATH_IMAGE_DIGEST": DIGEST,
        "GOLDEN_PATH_RELEASE_ID": RELEASE_ID,
        "GOLDEN_PATH_COMPANY_MCP_TOKEN": PAT,
    }
    env.update(overrides)
    return env


class EvidenceStepTests(unittest.TestCase):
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
        # Golden-Path-Variablen der Entwicklerumgebung entfernen, Systemvariablen bleiben.
        base = {k: v for k, v in os.environ.items() if not k.startswith(("GOLDEN_PATH_", "COMPANY_MCP_"))}
        base.update(env)
        buffer = io.StringIO()
        with mock.patch.dict(os.environ, base, clear=True):
            with redirect_stdout(buffer):
                code = run.main(argv or ["--steps-6-7", "--steps-8"])
        return code, buffer.getvalue()

    def _latest_evidence_step(self) -> dict:
        protocol = json.loads((self.out_dir / "latest-lauf.json").read_text(encoding="utf-8"))
        return next(step for step in protocol["steps"] if step["step"] == "evidence.ak1")

    def test_complete_evidence_passes_and_uses_pat_not_service_token(self):
        with FakeCompanyMcp(build_document()) as fake:
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 0, out)
        self.assertIn("evidence.ak1: bestanden", out)

        calls = fake.evidence_calls()
        self.assertEqual(
            [(c["method"], c["path"]) for c in calls],
            [("POST", f"{EVIDENCE_PATH}:build"), ("GET", EVIDENCE_PATH)],
        )
        for call in calls:
            self.assertEqual(call["headers"].get("authorization"), f"Bearer {PAT}")
            self.assertNotIn("x-company-mcp-token", call["headers"])

        step = self._latest_evidence_step()
        self.assertEqual(step["status"], "accepted")
        self.assertEqual(step["detail"]["violations"], [])
        self.assertEqual(step["detail"]["revision"], 1)
        self.assertEqual(validate_lauf(json.loads((self.out_dir / "latest-lauf.json").read_text(encoding="utf-8"))), [])

    def test_missing_ai_usage_fails_and_names_the_violation(self):
        with FakeCompanyMcp(build_document(ai_usage=[])) as fake:
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 1)
        self.assertIn("kein llm.run mit Kosten", out)
        self.assertIn("cost_eur", out)
        step = self._latest_evidence_step()
        self.assertEqual(step["status"], "failed")
        self.assertTrue(any("cost_eur" in v for v in step["detail"]["violations"]))

    def test_simulated_mode_makes_no_call_and_logs_skip(self):
        with FakeCompanyMcp(build_document()) as fake:
            code, out = self._run(_env(fake.url, mode="simulated"))
        self.assertEqual(code, 0, out)
        self.assertEqual(fake.seen, [])
        self.assertIn("evidence.ak1: übersprungen (simuliert)", out)
        step = self._latest_evidence_step()
        self.assertEqual(step["status"], "skipped")
        protocol = json.loads((self.out_dir / "latest-lauf.json").read_text(encoding="utf-8"))
        self.assertEqual(validate_lauf(protocol), [])

    def test_http_404_fails_with_clear_message_naming_the_release(self):
        with FakeCompanyMcp(build_document()) as fake:
            def reply(method, path, body):
                if method == "GET" and path == EVIDENCE_PATH:
                    return 404, {"status": "not_found", "message": "Noch kein Nachweis für Release v1.4.0 gebaut."}
                return fake._default_reply(method, path, body)

            fake.server.reply = reply
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 1)
        self.assertIn("Kein Nachweis für Release v1.4.0 gefunden (HTTP 404)", out)
        step = self._latest_evidence_step()
        self.assertEqual(step["status"], "failed")
        self.assertEqual(step["http_status"], 404)

    def test_missing_pat_fails_without_any_evidence_call(self):
        with FakeCompanyMcp(build_document()) as fake:
            code, _ = self._run(_env(fake.url, GOLDEN_PATH_COMPANY_MCP_TOKEN=""))
        self.assertEqual(code, 1)
        self.assertEqual(fake.evidence_calls(), [])
        self.assertIn("GOLDEN_PATH_COMPANY_MCP_TOKEN", self._latest_evidence_step()["detail"]["error"])

    def test_missing_criterion_is_named(self):
        doc = build_document()
        doc["specs"][0]["criteria"] = [c for c in doc["specs"][0]["criteria"] if c["id"] != "AK-3"]
        with FakeCompanyMcp(doc) as fake:
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 1)
        self.assertIn("Kriterium AK-3 fehlt in SPEC-GP-PASSWD", out)

    def test_gap_outside_ak1_keeps_the_verdict(self):
        doc = build_document(
            status="with_gaps",
            gaps=[{"code": "CRITERION_WITHOUT_EVIDENCE", "subject": "SPEC-GP-PASSWD AK-2", "reason": "AK-2 ohne Testbeleg"}],
        )
        with FakeCompanyMcp(doc) as fake:
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 0, out)
        self.assertIn("evidence.ak1: bestanden", out)
        self.assertIn("CRITERION_WITHOUT_EVIDENCE", out)
        self.assertIn("ohne AK-1-Bezug", out)

    def test_gap_on_ak1_point_changes_the_verdict(self):
        # Zwei Merges zur Demo-Spec; nur einer hat einen Pruefstand-Bericht. Die Luecke betrifft AK-1.
        doc = build_document(
            status="with_gaps",
            changes=[_change("task-passwd-1", MERGE_SHA), _change("task-passwd-2", "b" * 40, report=False)],
            gaps=[{
                "code": "MERGE_WITHOUT_REVIEW_REPORT",
                "subject": "task-passwd-2 / " + "b" * 40,
                "reason": "kein Prüfstand-Bericht",
            }],
        )
        with FakeCompanyMcp(doc) as fake:
            code, out = self._run(_env(fake.url))
        self.assertEqual(code, 1)
        self.assertIn("Lücke MERGE_WITHOUT_REVIEW_REPORT bei task-passwd-2", out)


if __name__ == "__main__":
    unittest.main()
