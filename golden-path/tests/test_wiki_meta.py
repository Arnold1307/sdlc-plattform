"""Unit tests for wiki factory-spec metadata parsing and company-brain Step 7."""

from __future__ import annotations

import json
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps.wiki import parse_factory_spec_meta, update_company_brain_page  # noqa: E402


class _FakeBrainHandler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        headers = {k.lower(): v for k, v in self.headers.items()}
        self.server.seen.append({"method": "POST", "path": self.path, "headers": headers, "body": body})
        if headers.get("x-company-brain-token") != "brain-secret":
            self._reply(401, {"error": "Dienst-Token fehlt oder ist ungültig."})
            return
        spec = body["spec_ref"]
        md = (
            "---\n"
            f"title: \"{body['title']}\"\n"
            "spec_ref:\n"
            f"  ref: {spec['ref']}\n"
            f"  version: \"{spec['version']}\"\n"
            f"  checksum: {spec['checksum']}\n"
            "---\n\n"
            f"{body['body']}\n"
        )
        self.server.stored_markdown = md
        self.server.stored_spec = spec
        self._reply(
            201,
            {
                "projectId": 7,
                "projectPath": body["projectPath"],
                "path": f"wiki/{body['page']}",
                "page": body["page"],
                "sha": body["sha"],
                "changedSince": True,
                "spec_ref": spec,
                "markdown": md,
                "eventDelivery": self.server.event_delivery,
                "receipt": {
                    "eventId": headers.get("x-sdlc-event-id"),
                    "receiver": "company-brain",
                    "status": "accepted",
                    "reason": None,
                    "receivedAt": "2026-11-21T14:00:00Z",
                    "traceId": headers.get("x-sdlc-trace-id"),
                },
            },
        )

    def do_GET(self) -> None:  # noqa: N802
        headers = {k.lower(): v for k, v in self.headers.items()}
        self.server.seen.append({"method": "GET", "path": self.path, "headers": headers, "body": None})
        if headers.get("x-company-brain-token") != "brain-secret":
            self._reply(401, {"error": "Dienst-Token fehlt oder ist ungültig."})
            return
        self._reply(
            200,
            {
                "projectId": 7,
                "projectPath": "demo/passwd",
                "page": "wiki/passwd-reset.md",
                "sha": "9f2c4a1b",
                "changedSince": True,
                "spec_ref": self.server.stored_spec,
                "markdown": self.server.stored_markdown,
            },
        )

    def _reply(self, status: int, payload: dict) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *_args) -> None:
        return


class CompanyBrainStep7DeliveryTests(unittest.TestCase):
    """Schritt 7 gilt nur als bestanden, wenn wiki.updated tatsächlich zugestellt wurde."""

    def _run(self, delivery: str) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeBrainHandler)
        server.seen = []
        server.stored_markdown = ""
        server.stored_spec = {}
        server.event_delivery = delivery
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            update_company_brain_page(
                company_brain_url=f"http://127.0.0.1:{server.server_address[1]}",
                service_token="brain-secret",
                merge_sha="9f2c4a1b",
                base_sha="3a7d1e0f",
                spec_meta={"ref": "SPEC-GP-PASSWD", "version": "1", "checksum": "sha256:" + "c" * 64},
                trace_id="e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
            )
        finally:
            server.shutdown()

    def test_skipped_event_fails_step_7(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht zugestellt"):
            self._run("skipped")

    def test_failed_event_fails_step_7(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht zugestellt"):
            self._run("failed")

    def test_sent_event_passes_step_7(self) -> None:
        self._run("sent")


class ParseFactorySpecMetaTests(unittest.TestCase):
    def test_reads_demo_frontmatter(self) -> None:
        md = (ROOT / "demo" / "password-reset.factory-spec.md").read_text(encoding="utf-8")
        meta = parse_factory_spec_meta(md)
        self.assertEqual(meta["ref"], "SPEC-GP-PASSWD")
        self.assertEqual(meta["version"], "1")
        self.assertTrue(meta["checksum"].startswith("sha256:"))

    def test_missing_frontmatter_raises(self) -> None:
        with self.assertRaises(RuntimeError):
            parse_factory_spec_meta("# no frontmatter\n")

    def test_updates_and_verifies_company_brain_page(self) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeBrainHandler)
        server.seen = []
        server.stored_markdown = ""
        server.stored_spec = {}
        server.event_delivery = "sent"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_address[1]}"
            spec_meta = {
                "ref": "SPEC-GP-PASSWD",
                "version": "1",
                "checksum": "sha256:" + "c" * 64,
                "title": "Passwort zurücksetzen",
            }
            result = update_company_brain_page(
                company_brain_url=url,
                service_token="brain-secret",
                merge_sha="9f2c4a1b",
                base_sha="3a7d1e0f",
                spec_meta=spec_meta,
                trace_id="e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
            )
            self.assertEqual(result["http_status"], 201)
            self.assertEqual(result["project_id"], 7)
            self.assertEqual(result["path"], "wiki/passwd-reset.md")
            self.assertTrue(result["changedSince"])
            self.assertEqual(result["receipt"]["receiver"], "company-brain")
            self.assertEqual(len(server.seen), 2)
            self.assertEqual(server.seen[0]["method"], "POST")
            self.assertEqual(server.seen[0]["path"], "/api/local/pages")
            self.assertEqual(server.seen[1]["method"], "GET")
            self.assertIn("/api/local/pages?ref=", server.seen[1]["path"])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
