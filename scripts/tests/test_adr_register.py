"""Tests für scripts/adr-register.py (WS-20 T6, A-4)."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "adr-register.py"
REAL_ADR_DIR = Path(__file__).resolve().parents[2] / "adr"


def load():
    spec = importlib.util.spec_from_file_location("adr_register", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ADR_TEXT = """# ADR-001: Quelle der Wahrheit für Skills

Status: Angenommen · 10.11.2026 · Entscheidung E1 · Spec WS-08

## Kontext

Text ohne Spec-Pfad.
"""


class AdrRegisterTest(unittest.TestCase):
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

    def test_adr_with_title_status_and_date_is_recognized(self):
        path = self.write("ADR-001-skills.md", ADR_TEXT)
        entry, warnings = self.mod.parse_adr(path)
        self.assertEqual(warnings, [])
        self.assertEqual(entry.adr_id, "ADR-001")
        self.assertEqual(entry.title, "Quelle der Wahrheit für Skills")
        self.assertEqual(entry.status, "Angenommen")
        self.assertEqual(entry.date, "10.11.2026")

    def test_real_adrs_in_repo_are_all_recognized_without_warnings(self):
        entries, warnings = self.mod.collect([REAL_ADR_DIR])
        self.assertEqual(warnings, [])
        self.assertEqual(
            [e.adr_id for e in entries],
            ["ADR-001", "ADR-002", "ADR-003", "ADR-004", "ADR-005"],
        )

    def test_file_without_header_gives_warning_instead_of_crash(self):
        path = self.write("ADR-009-ohne-kopf.md", "Nur Fließtext, keine Kopfzeilen.\n")
        entry, warnings = self.mod.parse_adr(path)
        self.assertEqual(entry.adr_id, "ADR-009")
        self.assertEqual(entry.title, "fehlt")
        self.assertEqual(entry.status, "fehlt")
        self.assertEqual(entry.date, "fehlt")
        self.assertTrue(any("ADR-009" in w for w in warnings), warnings)

    def test_collect_keeps_broken_file_visible_and_reports_warning(self):
        self.write("ADR-001-ok.md", ADR_TEXT)
        self.write("ADR-002-kaputt.md", "kein Kopf\n")
        entries, warnings = self.mod.collect([self.root])
        self.assertEqual([e.adr_id for e in entries], ["ADR-001", "ADR-002"])
        self.assertTrue(warnings)

    def test_output_is_sorted_by_id_regardless_of_creation_order(self):
        self.write("ADR-010-zehn.md", ADR_TEXT.replace("ADR-001", "ADR-010"))
        self.write("ADR-002-zwei.md", ADR_TEXT.replace("ADR-001", "ADR-002"))
        self.write("ADR-001-eins.md", ADR_TEXT)
        entries, _ = self.mod.collect([self.root])
        self.assertEqual([e.adr_id for e in entries], ["ADR-001", "ADR-002", "ADR-010"])

    def test_render_is_deterministic(self):
        self.write("ADR-002-zwei.md", ADR_TEXT.replace("ADR-001", "ADR-002"))
        self.write("ADR-001-eins.md", ADR_TEXT)
        first = self.mod.render(*self.mod.collect([self.root]))
        second = self.mod.render(*self.mod.collect([self.root]))
        self.assertEqual(first, second)

    def test_affected_specs_are_read_from_spec_references(self):
        text = (
            "# ADR-005: Test\n\nStatus: Angenommen · 01.01.2026 · Spec WS-08\n\n"
            "Betrifft specs/20-architektur-und-design.md und specs/08-skills.md.\n"
            "Siehe auch specs/20-architektur-und-design.md.\n"
        )
        entry, _ = self.mod.parse_adr(self.write("ADR-005-test.md", text))
        self.assertEqual(
            list(entry.specs),
            ["specs/08-skills.md", "specs/20-architektur-und-design.md"],
        )

    def test_plain_spec_name_without_path_is_not_a_reference(self):
        entry, _ = self.mod.parse_adr(self.write("ADR-001-skills.md", ADR_TEXT))
        self.assertEqual(list(entry.specs), [])

    def test_render_contains_table_header_and_row(self):
        self.write("ADR-001-skills.md", ADR_TEXT)
        out = self.mod.render(*self.mod.collect([self.root]))
        self.assertIn("| ID | Titel | Status | Datum | Betroffene Specs |", out)
        self.assertIn(
            "| ADR-001 | Quelle der Wahrheit für Skills | Angenommen | 10.11.2026 |",
            out,
        )

    def test_missing_directory_is_a_warning_not_an_error(self):
        entries, warnings = self.mod.collect([self.root / "gibt-es-nicht"])
        self.assertEqual(entries, [])
        self.assertTrue(any("gibt-es-nicht" in w for w in warnings), warnings)

    def test_main_writes_register_file_for_given_dir(self):
        self.write("ADR-001-skills.md", ADR_TEXT)
        out_file = self.root / "REGISTER.md"
        code = self.mod.main(["--dir", str(self.root), "--output", str(out_file)])
        self.assertEqual(code, 0)
        self.assertIn("ADR-001", out_file.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
