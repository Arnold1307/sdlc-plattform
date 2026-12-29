"""Tests für scripts/flaky-detect.py (WS-21 T8, A-7).

Flaky = im selben Commit einmal grün (passed) und einmal rot (failed oder error).
Übersprungene Läufe (skipped) zählen weder als grün noch als rot.
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "flaky-detect.py"


def load():
    spec = importlib.util.spec_from_file_location("flaky_detect", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def junit(*cases):
    """Baut ein kleines JUnit-XML. cases: (classname, name, status) mit status
    passed | failed | error | skipped."""
    parts = []
    for classname, name, status in cases:
        head = f'<testcase classname="{classname}" name="{name}" time="0.01">'
        body = {
            "passed": "",
            "failed": '<failure message="boom">AssertionError</failure>',
            "error": '<error message="kaputt">RuntimeError</error>',
            "skipped": "<skipped/>",
        }[status]
        parts.append(head + body + "</testcase>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<testsuites><testsuite name="suite" tests="{len(cases)}">'
        + "".join(parts)
        + "</testsuite></testsuites>\n"
    )


class FlakyDetectTest(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def report(self, rel, *cases):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(junit(*cases), encoding="utf-8")
        return path

    def test_green_in_one_run_and_red_in_another_is_flaky(self):
        runs = {
            "lauf-1.xml": self.mod.read_report(self.report("a.xml", ("svc.Pay", "charges", "passed"))),
            "lauf-2.xml": self.mod.read_report(self.report("b.xml", ("svc.Pay", "charges", "failed"))),
        }
        flaky = self.mod.find_flaky(runs)
        self.assertEqual(len(flaky), 1)
        self.assertEqual(flaky[0].test, ("svc.Pay", "charges"))
        self.assertEqual(flaky[0].green, ("lauf-1.xml",))
        self.assertEqual(flaky[0].red, ("lauf-2.xml",))

    def test_always_green_or_always_red_is_not_flaky(self):
        runs = {
            "lauf-1": {("a", "gruen"): "passed", ("a", "rot"): "failed"},
            "lauf-2": {("a", "gruen"): "passed", ("a", "rot"): "failed"},
        }
        self.assertEqual(self.mod.find_flaky(runs), [])

    def test_skipped_run_counts_neither_as_green_nor_red(self):
        runs = {
            "lauf-1": {("a", "t"): "passed"},
            "lauf-2": {("a", "t"): "skipped"},
        }
        self.assertEqual(self.mod.find_flaky(runs), [])

    def test_error_element_counts_as_red(self):
        runs = {
            "lauf-1": self.mod.read_report(self.report("a.xml", ("a", "t", "passed"))),
            "lauf-2": self.mod.read_report(self.report("b.xml", ("a", "t", "error"))),
        }
        self.assertEqual(len(self.mod.find_flaky(runs)), 1)

    def test_directory_input_writes_flaky_md_with_test_and_runs(self):
        reports = self.root / "reports"
        self.report("reports/lauf-1/junit.xml", ("svc.Pay", "charges", "passed"), ("a", "stabil", "passed"))
        self.report("reports/lauf-2/junit.xml", ("svc.Pay", "charges", "failed"), ("a", "stabil", "passed"))
        out = self.root / "flaky.md"
        self.assertEqual(self.mod.main([str(reports), "--out", str(out)]), 0)
        text = out.read_text(encoding="utf-8")
        self.assertIn("svc.Pay.charges", text)
        self.assertIn("lauf-1/junit.xml", text)
        self.assertIn("lauf-2/junit.xml", text)
        self.assertNotIn("a.stabil", text)

    def test_flaky_md_states_when_nothing_is_flaky(self):
        self.report("l1.xml", ("a", "t", "passed"))
        self.report("l2.xml", ("a", "t", "passed"))
        out = self.root / "flaky.md"
        self.assertEqual(self.mod.main([str(self.root / "l1.xml"), str(self.root / "l2.xml"), "--out", str(out)]), 0)
        self.assertIn("Keine flaky Tests", out.read_text(encoding="utf-8"))

    def test_malformed_xml_returns_exit_code_2_and_names_file(self):
        bad = self.root / "kaputt.xml"
        bad.write_text("<testsuite><testcase", encoding="utf-8")
        with self.assertRaises(ValueError) as ctx:
            self.mod.read_report(bad)
        self.assertIn("kaputt.xml", str(ctx.exception))
        self.assertEqual(self.mod.main([str(bad), "--out", str(self.root / "x.md")]), 2)

    def test_missing_input_returns_exit_code_2(self):
        self.assertEqual(self.mod.main([str(self.root / "gibt-es-nicht.xml"), "--out", str(self.root / "x.md")]), 2)


if __name__ == "__main__":
    unittest.main()
