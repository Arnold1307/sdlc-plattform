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

from steps.wiki import (  # noqa: E402
    await_event_at_company_mcp,
    parse_factory_spec_meta,
    update_company_brain_page,
)


def _verified(event_id: str) -> dict:
    """Prüfung, die company-mcp den Empfang bestätigen lässt."""
    return {"event_id": event_id}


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
                "spec_ref": self._returned_spec(spec),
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
                "markdown": self._returned_markdown(),
            },
        )

    # Schalter für Fehlerfälle; standardmäßig liefert der Fake korrekte Antworten.
    def _returned_spec(self, spec: dict) -> dict:
        if getattr(self.server, "tamper_spec_version", False):
            return {**spec, "version": "99"}
        return spec

    def _returned_markdown(self) -> str:
        md = self.server.stored_markdown
        if getattr(self.server, "strip_checksum", False):
            return md.replace("sha256:" + "c" * 64, "")
        return md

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

    def _run_unchecked(self, delivery: str) -> None:
        self._run(delivery, verify_event=None)

    def _run(self, delivery: str, verify_event=_verified) -> None:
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
                verify_event=verify_event,
                trace_id="e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
            )
        finally:
            server.shutdown()
            server.server_close()

    def test_skipped_event_fails_step_7(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht eingereiht"):
            self._run("skipped")

    def test_failed_event_fails_step_7(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht eingereiht"):
            self._run("failed")

    def test_queued_event_passes_step_7_when_company_mcp_has_it(self) -> None:
        self._run("queued")

    def test_queued_event_without_company_mcp_check_fails_closed(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht geprüft"):
            self._run_unchecked("queued")

    def test_sent_is_no_longer_a_valid_delivery_state(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht eingereiht"):
            self._run("sent")

    def test_failed_check_at_company_mcp_fails_step_7(self) -> None:
        def missing(event_id: str) -> dict:
            raise RuntimeError("nicht angekommen")

        with self.assertRaisesRegex(RuntimeError, "nicht angekommen"):
            self._run("queued", verify_event=missing)


class CompanyBrainStep7ErrorTests(unittest.TestCase):
    """Jeder Fehlerpfad in Schritt 7 muss abbrechen, statt still als bestanden durchzugehen."""

    SPEC = {"ref": "SPEC-GP-PASSWD", "version": "1", "checksum": "sha256:" + "c" * 64}

    def _start(self, **flags) -> ThreadingHTTPServer:
        server = ThreadingHTTPServer(("127.0.0.1", 0), _FakeBrainHandler)
        server.seen = []
        server.stored_markdown = ""
        server.stored_spec = {}
        server.event_delivery = "queued"
        for name, value in flags.items():
            setattr(server, name, value)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server

    def _call(self, url: str, token: str = "brain-secret") -> dict:
        return update_company_brain_page(
            company_brain_url=url,
            service_token=token,
            merge_sha="9f2c4a1b",
            base_sha="3a7d1e0f",
            spec_meta=dict(self.SPEC),
            trace_id="e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6",
            verify_event=_verified,
        )

    def test_wrong_service_token_is_rejected_with_http_401(self) -> None:
        server = self._start()
        url = f"http://127.0.0.1:{server.server_address[1]}"
        with self.assertRaisesRegex(RuntimeError, "HTTP 401"):
            self._call(url, token="falsch")

    def test_unreachable_company_brain_is_reported(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht erreichbar"):
            self._call("http://127.0.0.1:1")

    def test_returned_spec_ref_must_match_sent_spec(self) -> None:
        server = self._start(tamper_spec_version=True)
        url = f"http://127.0.0.1:{server.server_address[1]}"
        with self.assertRaisesRegex(RuntimeError, "spec_ref in Antwort weicht ab"):
            self._call(url)

    def test_page_without_checksum_fails_verification(self) -> None:
        server = self._start(strip_checksum=True)
        url = f"http://127.0.0.1:{server.server_address[1]}"
        with self.assertRaisesRegex(RuntimeError, "Spec-Checksum"):
            self._call(url)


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
        server.event_delivery = "queued"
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
                verify_event=_verified,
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


class AwaitEventAtCompanyMcpTests(unittest.TestCase):
    """Golden-Path-Schritt 7 wartet, bis company-mcp das Ereignis unter dem Mandanten liefert."""

    EVENT = "c2d7e9f1-4a6b-4c8d-9e0f-1a2b3c4d5e6f"

    def _await(self, responses: list, timeout_s: float = 10.0) -> dict:
        calls = {"n": 0, "t": 0.0, "sleeps": 0}

        def fetch(url, headers):
            calls["n"] += 1
            return responses[min(calls["n"] - 1, len(responses) - 1)]

        def sleep(seconds):
            calls["sleeps"] += 1
            calls["t"] += seconds

        def monotonic():
            return calls["t"]

        self.calls = calls
        return await_event_at_company_mcp(
            "http://mcp/api/v1/events", "token", "tenant", self.EVENT,
            timeout_s=timeout_s, interval_s=2.0, fetch=fetch, sleep=sleep, monotonic=monotonic,
        )

    def test_returns_as_soon_as_company_mcp_has_the_event(self) -> None:
        body = {"event_id": self.EVENT, "event_type": "wiki.updated"}
        result = self._await([(200, body)])
        self.assertEqual(result, body)
        self.assertEqual(self.calls["sleeps"], 0)

    def test_retries_on_404_and_unreachable_until_found(self) -> None:
        body = {"event_id": self.EVENT}
        result = self._await([(404, {}), None, (200, body)])
        self.assertEqual(result, body)
        self.assertEqual(self.calls["sleeps"], 2)

    def test_times_out_when_company_mcp_never_has_it(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht bei company-mcp angekommen"):
            self._await([(404, {})], timeout_s=6.0)

    def test_answer_for_another_event_id_does_not_count(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "nicht bei company-mcp angekommen"):
            self._await([(200, {"event_id": "anderes-ereignis"})], timeout_s=4.0)
