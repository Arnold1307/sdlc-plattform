"""Tests fuer probe.py (WS-23 T7, A-7).

Gegen einen lokalen Fake-Server auf 127.0.0.1, nicht gegen echte Dienste.

Ausfuehren aus sdlc-plattform/observability:
    python -m unittest discover -s scripts/tests -p "test_probe.py" -v
"""

import contextlib
import io
import json
import socket
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
OBS_DIR = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import probe  # noqa: E402


class FakeHandler(BaseHTTPRequestHandler):
    ROUTES = {
        "/healthz": (200, b'{"status":"UP"}'),
        "/boom": (500, b"kaputt"),
        "/api/auth-required": (401, b"unauthorized"),
    }

    def do_GET(self):  # noqa: N802
        if self.path == "/slow":
            time.sleep(1.5)
            self.send_response(200)
            self.end_headers()
            return
        status, body = self.ROUTES.get(self.path, (404, b"nicht gefunden"))
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # Testausgabe ruhig halten
        pass


def closed_port_url(path="/healthz"):
    """URL auf einen Port, auf dem nichts lauscht (Verbindung wird abgelehnt)."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    return f"http://127.0.0.1:{port}{path}"


class ProbeTestBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def url(self, path):
        return f"http://127.0.0.1:{self.port}{path}"


class CheckUrlTest(ProbeTestBase):
    def test_erfolg_wird_gemeldet(self):
        result = probe.check_url(self.url("/healthz"), expect=None, timeout=2)
        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], 200)
        self.assertIsNone(result["error"])

    def test_ausfall_500_wird_erkannt(self):
        result = probe.check_url(self.url("/boom"), expect=None, timeout=2)
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], 500)

    def test_verbindung_abgelehnt_wird_erkannt_ohne_exception(self):
        result = probe.check_url(closed_port_url(), expect=None, timeout=2)
        self.assertFalse(result["ok"])
        self.assertIsNone(result["status"])
        self.assertTrue(result["error"])

    def test_timeout_wird_erkannt(self):
        result = probe.check_url(self.url("/slow"), expect=None, timeout=0.3)
        self.assertFalse(result["ok"])
        self.assertTrue(result["error"])

    def test_erwarteter_status_401_ist_erfolg(self):
        result = probe.check_url(self.url("/api/auth-required"), expect=401, timeout=2)
        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], 401)

    def test_falscher_status_bei_erwartetem_401_ist_ausfall(self):
        result = probe.check_url(self.url("/healthz"), expect=401, timeout=2)
        self.assertFalse(result["ok"])

    def test_unbekannter_pfad_404_ist_ausfall(self):
        result = probe.check_url(self.url("/gibt-es-nicht"), expect=None, timeout=2)
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], 404)


class ProbeServiceTest(ProbeTestBase):
    def test_prueft_health_und_fachlichen_endpunkt(self):
        cfg = {"health_url": self.url("/healthz"), "functional_url": self.url("/api/auth-required"), "functional_expect": 401}
        results = probe.probe_service("speclab", cfg, timeout=2)
        self.assertEqual([r["check"] for r in results], ["health", "functional"])
        self.assertTrue(all(r["ok"] for r in results))

    def test_ohne_fachlichen_endpunkt_nur_health(self):
        results = probe.probe_service("x", {"health_url": self.url("/healthz")}, timeout=2)
        self.assertEqual([r["check"] for r in results], ["health"])

    def test_ausfall_des_health_wird_nicht_maskiert(self):
        cfg = {"health_url": closed_port_url(), "functional_url": self.url("/healthz")}
        results = probe.probe_service("x", cfg, timeout=2)
        by_check = {r["check"]: r for r in results}
        self.assertFalse(by_check["health"]["ok"])
        self.assertTrue(by_check["functional"]["ok"])

    def test_dienst_ohne_probe_liefert_keine_ergebnisse(self):
        self.assertEqual(probe.probe_service("pruefstand", {}, timeout=2), [])


class MainTest(ProbeTestBase):
    def _slo_dir(self, tmp, health_url):
        slo_dir = Path(tmp) / "slo"
        slo_dir.mkdir()
        (slo_dir / "fake.yaml").write_text(
            "service: fake\nwindow: 28d\nobjectives:\n  availability:\n    target: 0.995\n"
            f"probe:\n  health_url: {health_url}\n",
            encoding="utf-8",
        )
        return slo_dir

    def test_once_meldet_erfolg_mit_exit_0_und_json_zeile(self):
        with tempfile.TemporaryDirectory() as tmp:
            slo_dir = self._slo_dir(tmp, self.url("/healthz"))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = probe.main(["--slo-dir", str(slo_dir), "--once"])
            self.assertEqual(code, 0)
            line = json.loads(out.getvalue().strip().splitlines()[0])
            self.assertEqual(line["service"], "fake")
            self.assertTrue(line["ok"])

    def test_once_meldet_ausfall_mit_exit_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            slo_dir = self._slo_dir(tmp, closed_port_url())
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = probe.main(["--slo-dir", str(slo_dir), "--once"])
            self.assertEqual(code, 1)
            line = json.loads(out.getvalue().strip().splitlines()[0])
            self.assertFalse(line["ok"])

    def test_echte_slo_dateien_liefern_probe_ziele_ohne_netzwerk(self):
        targets = probe.targets_from_dir(OBS_DIR / "slo")
        names = sorted({t["service"] for t in targets})
        self.assertEqual(names, ["actor", "company-brain", "company-mcp", "speclab"])
        self.assertTrue(all(t["url"].startswith("http://localhost:") for t in targets if t["check"] == "health"))


if __name__ == "__main__":
    unittest.main()
