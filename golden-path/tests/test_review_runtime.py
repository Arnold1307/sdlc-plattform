"""Regressionen für tatsächlich ausgeführte Prüfstand-Unterprozesse."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps import review


class ReviewRuntimeTests(unittest.TestCase):
    def test_subprocess_loads_workspace_contracts_instead_of_global_cache(self):
        result = review._run([
            sys.executable, "-c",
            "import sdlc_contracts; print(sdlc_contracts.__file__)",
        ])
        self.assertEqual(result.returncode, 0, result.stderr)
        actual = Path(result.stdout.strip()).resolve()
        self.assertTrue(actual.is_relative_to(ROOT.parents[1] / "sdlc-contracts"), actual)

    def test_workdir_outside_output_is_rejected_without_deleting_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "golden-path"
            (root / "demo").mkdir(parents=True)
            (root / "demo/demo-repo.bundle").touch()
            unrelated = root / "keep-my-files"
            unrelated.mkdir()
            marker = unrelated / "marker.txt"
            marker.write_text("behalten", encoding="utf-8")
            clone_failed = subprocess.CompletedProcess([], 1, "", "not a bundle")
            with mock.patch.object(review, "_run", return_value=clone_failed):
                with self.assertRaisesRegex(RuntimeError, "Arbeitsverzeichnis"):
                    review.prepare_workdir(root, unrelated)
            self.assertEqual(marker.read_text(encoding="utf-8"), "behalten")

    def test_host_exporter_gets_base_endpoint_because_otlp_appends_the_traces_path(self):
        # Regression: mit vollem Pfad exportierte der Prüfstand nach
        # .../v1/traces/v1/traces (HTTP 404), daher fehlte pruefstand in Tempo.
        for configured, expected in (
            ("http://localhost:4318/v1/traces", "http://localhost:4318"),
            ("http://localhost:4318/", "http://localhost:4318"),
            ("http://localhost:4318", "http://localhost:4318"),
        ):
            captured = {}

            def capture(cmd, **kwargs):
                captured.update(kwargs["env"])
                raise RuntimeError("stop after env capture")

            with tempfile.TemporaryDirectory() as directory, \
                 mock.patch.dict(os.environ, {"PRUEFSTAND_OTLP_ENDPOINT": configured}), \
                 mock.patch.object(review.subprocess, "run", side_effect=capture):
                report = Path(directory) / "report.json"
                report.write_text("{}", encoding="utf-8")
                with self.assertRaisesRegex(RuntimeError, "stop after env capture"):
                    review.run_handoff(
                        report_path=report, handoff_path=Path(directory) / "h.json",
                        task_id="t", actor_url="http://actor", token="x", commit="a" * 40,
                    )
            self.assertEqual(captured["OTEL_EXPORTER_OTLP_ENDPOINT"], expected, configured)

    def test_handoff_cli_continues_the_run_trace_over_real_http(self):
        received = []

        class Receiver(BaseHTTPRequestHandler):
            def do_POST(self):
                received.append(dict(self.headers))
                self.rfile.read(int(self.headers["Content-Length"]))
                body = json.dumps({"status": "received", "disposition": "accepted"}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Receiver)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as directory:
                report = Path(directory) / "report.json"
                report.write_text(json.dumps({
                    "schema_version": 2, "project": "demo/passwd",
                    "commit_sha": "a" * 40, "rule_version": "test", "findings": [],
                }), encoding="utf-8")
                with mock.patch.dict(os.environ, {"TRACEPARENT": "00-" + "b" * 32 + "-" + "c" * 16 + "-01"}):
                    result = review.run_handoff(
                        report_path=report, handoff_path=Path(directory) / "handoff.json",
                        task_id="test-task", actor_url=f"http://127.0.0.1:{server.server_port}",
                        token="test-only", commit="a" * 40,
                    )
                self.assertEqual(result["delivery"]["status"], "delivered")
            header = next((value for key, value in received[0].items() if key.lower() == "traceparent"), "")
            self.assertRegex(header, r"^00-" + "b" * 32 + r"-[0-9a-f]{16}-01$")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

    def test_brain_review_posts_diff_with_token_and_traceparent(self):
        received: list[tuple[dict[str, str], dict[str, object]]] = []

        class BrainHandler(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers["Content-Length"])
                payload = json.loads(self.rfile.read(length).decode("utf-8"))
                received.append((dict(self.headers), payload))
                body = json.dumps({
                    "ok": True,
                    "reasons": [],
                    "checkedSpecs": ["wiki/passwd.md"],
                }).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), BrainHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as directory:
                diff = Path(directory) / "passwd.diff"
                diff.write_text("diff --git a/app.py b/app.py\n+ok = True\n", encoding="utf-8")
                out = Path(directory) / "brain-review.json"
                findings = Path(directory) / "brain-findings.json"
                res = review.run_brain_review(
                    diff_path=diff,
                    project="demo-passwd",
                    commit="a" * 40,
                    brain_url=f"http://127.0.0.1:{server.server_port}",
                    brain_token="golden-path-brain-token",
                    out_path=out,
                    findings_path=findings,
                    trace_id="d" * 32,
                )
                self.assertEqual(res["exit_code"], 0)
                self.assertTrue(res["decision"]["ok"])
                self.assertTrue(out.is_file())
                self.assertTrue(findings.is_file())
                findings_json = json.loads(findings.read_text(encoding="utf-8"))
                self.assertEqual(findings_json["findings"], [])
            headers, body = received[0]
            token_hdr = next((v for k, v in headers.items() if k.lower() == "x-company-brain-token"), "")
            trace_hdr = next((v for k, v in headers.items() if k.lower() == "traceparent"), "")
            self.assertEqual(token_hdr, "golden-path-brain-token")
            self.assertRegex(trace_hdr, r"^00-" + "d" * 32 + r"-[0-9a-f]{16}-01$")
            self.assertEqual(body["project"], "demo-passwd")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
