"""Tests für scripts/event-registry-check.py (Ereignisregister docs/event-registry.md)."""
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "event-registry-check.py"
PLATTFORM = Path(__file__).resolve().parents[2]
REAL_REGISTER = PLATTFORM / "docs" / "event-registry.md"
REAL_ROOT = PLATTFORM.parent

HEADER = (
    "| Typ | Zweck | Absender | Empfänger | Status | Fixture | Payload-Schema | Quelle |\n"
    "|---|---|---|---|---|---|---|---|\n"
)
VALID_FIXTURE = "sdlc-contracts/fixtures/events/valid/a.json"


def load():
    spec = importlib.util.spec_from_file_location("event_registry_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def row(typ, status="Entwurf", fixture="fehlt", payload="fehlt"):
    return f"| `{typ}` | Zweck | geplant | company-mcp | {status} | {fixture} | {payload} | WS-01 |\n"


class EventRegistryTest(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def fixture(self, event_type, name="a.json", kind="valid"):
        body = {"event_id": "3f2504e0-4f89-41d3-9a0c-0305e82c3301", "event_type": event_type}
        return self.write(f"sdlc-contracts/fixtures/events/{kind}/{name}", json.dumps(body))

    def check(self, register_text):
        return self.mod.check(self.mod.parse_register(register_text), self.root)

    def test_fixture_type_that_is_in_register_passes(self):
        self.fixture("spec.approved")
        text = HEADER + row("spec.approved", fixture=f"`{VALID_FIXTURE}`")
        self.assertEqual(self.check(text), [])

    def test_unknown_event_type_in_fixture_is_reported(self):
        self.fixture("foo.unbekannt")
        text = HEADER + row("spec.approved")
        findings = self.check(text)
        self.assertTrue(any("foo.unbekannt" in f and "nicht im Register" in f for f in findings), findings)

    def test_invalid_fixture_with_unknown_type_is_reported_too(self):
        self.fixture("bar.unbekannt", name="kaputt.json", kind="invalid")
        findings = self.check(HEADER + row("spec.approved"))
        self.assertTrue(any("bar.unbekannt" in f for f in findings), findings)

    def test_umgesetzt_without_fixture_is_reported(self):
        text = HEADER + row("llm.run", status="umgesetzt lokal", fixture="fehlt")
        findings = self.check(text)
        self.assertTrue(any("llm.run" in f and "umgesetzt" in f and "Fixture" in f for f in findings), findings)

    def test_umgesetzt_with_existing_fixture_passes(self):
        self.fixture("test.completed")
        text = HEADER + row("test.completed", status="umgesetzt lokal", fixture="`sdlc-contracts/fixtures/events/valid/a.json`")
        self.assertEqual(self.check(text), [])

    def test_payload_schema_that_exists_passes(self):
        self.write("sdlc-contracts/schemas/payloads/x.payload.schema.json", "{}")
        text = HEADER + row("spec.approved", payload="`sdlc-contracts/schemas/payloads/x.payload.schema.json` (vorläufig)")
        self.assertEqual(self.check(text), [])

    def test_payload_schema_fehlt_passes(self):
        self.assertEqual(self.check(HEADER + row("spec.approved", payload="fehlt")), [])

    def test_payload_schema_pointing_to_missing_file_is_reported(self):
        text = HEADER + row("spec.approved", payload="`sdlc-contracts/schemas/payloads/gibt-es-nicht.json` (vorläufig)")
        findings = self.check(text)
        self.assertTrue(any("gibt-es-nicht.json" in f for f in findings), findings)

    def test_payload_schema_with_other_value_is_reported(self):
        findings = self.check(HEADER + row("spec.approved", payload="vielleicht"))
        self.assertTrue(any("Payload-Schema" in f for f in findings), findings)

    def test_unknown_status_is_reported(self):
        findings = self.check(HEADER + row("spec.approved", status="fast fertig"))
        self.assertTrue(any("Status" in f for f in findings), findings)

    def test_missing_table_raises_register_error(self):
        with self.assertRaises(self.mod.RegisterError):
            self.mod.parse_register("# Kein Register\n\nText ohne Tabelle.\n")

    def test_wrong_header_raises_register_error(self):
        with self.assertRaises(self.mod.RegisterError):
            self.mod.parse_register("| Typ | Zweck |\n|---|---|\n| `a.b` | x |\n")

    def test_main_exit_codes(self):
        reg = self.write("reg.md", HEADER + row("spec.approved"))
        self.fixture("spec.approved")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.mod.main(["--register", str(reg), "--root", str(self.root)]), 0)
            self.fixture("nicht.registriert", name="b.json")
            self.assertEqual(self.mod.main(["--register", str(reg), "--root", str(self.root)]), 1)
            broken = self.write("kaputt.md", "kein register\n")
            self.assertEqual(self.mod.main(["--register", str(broken), "--root", str(self.root)]), 2)
            self.assertEqual(self.mod.main(["--register", str(self.root / "fehlt.md"), "--root", str(self.root)]), 2)

    def test_real_register_passes_against_real_contracts(self):
        self.assertTrue(REAL_REGISTER.exists(), "docs/event-registry.md fehlt")
        with contextlib.redirect_stdout(io.StringIO()):
            code = self.mod.main(["--register", str(REAL_REGISTER), "--root", str(REAL_ROOT)])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
