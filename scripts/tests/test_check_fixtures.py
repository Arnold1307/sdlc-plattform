"""Tests für scripts/check-fixtures.py (WS-21 T5, AK-3)."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check-fixtures.py"


def load():
    spec = importlib.util.spec_from_file_location("check_fixtures", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class CheckFixturesTest(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_real_address_is_reported_with_file_and_line(self):
        self.write("events/a.json", '{\n  "approved_by": "max.muster@firma.de"\n}\n')
        findings = self.mod.scan([self.root])
        self.assertEqual(len(findings), 1)
        self.assertTrue(findings[0].path.name == "a.json")
        self.assertEqual(findings[0].line, 2)
        self.assertEqual(findings[0].value, "max.muster@firma.de")

    def test_reserved_example_domains_are_allowed(self):
        self.write("b.md", "a@example.org b@example.com c@test.example.net d@demo.invalid\n")
        self.assertEqual(self.mod.scan([self.root]), [])

    def test_service_semver_identifiers_are_not_reported_as_emails(self):
        self.write("events/r.json", '{"release_id": "shop-backend@3.3.0", "other": "sdlc-plattform@1.4.1", "by": "max@firma.de"}\n')
        findings = self.mod.scan([self.root])
        self.assertEqual([f.value for f in findings], ["max@firma.de"])

    def test_main_exits_non_zero_on_finding_and_zero_when_clean(self):
        clean = self.write("clean/c.json", '{"by": "freigabe@example.org"}')
        self.assertEqual(self.mod.main([str(clean.parent)]), 0)
        self.write("dirty/d.json", '{"by": "jemand@echte-firma.de"}')
        self.assertEqual(self.mod.main([str(self.root / "dirty")]), 1)

    def test_binary_and_unrelated_files_are_ignored(self):
        (self.root / "bild.png").write_bytes(b"\x89PNG jemand@echte-firma.de")
        self.assertEqual(self.mod.scan([self.root]), [])


if __name__ == "__main__":
    unittest.main()
