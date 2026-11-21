"""Tests fuer scripts/catalog-check.py (Dienstkatalog catalog.yaml).

Ausfuehren aus sdlc-plattform:
    python -m unittest discover -s scripts/tests -v
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "catalog-check.py"


def load():
    spec = importlib.util.spec_from_file_location("catalog_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def eintrag(entfernen=(), **ueberschreibe):
    felder = {
        "name": "SpecLab",
        "ordner": "SpecLab",
        "rolle_in_kette": "liefern",
        "stack": ["Spring Boot 4.1", "React 19"],
        "repo_remote": "https://github.com/Arnold1307/SpecLab.git",
        "vertraege": ["factory-spec/v1"],
        "produziert_ereignisse": [],
        "konsumiert_ereignisse": ["release.deployed"],
        "owner": "zu benennen",
        "status": "aktiv",
        "slo": "observability/slo/speclab.yaml",
        "runbook": "observability/runbooks/speclab.md",
        "dashboard": "observability/dashboards/sdlc-slo-speclab.json",
    }
    felder.update(ueberschreibe)
    for schluessel in entfernen:
        felder.pop(schluessel, None)
    return felder


def render(eintraege):
    """Schreibt die Teilmenge, die catalog.yaml nutzt: Mappings, Listen, gequotete Skalare."""
    zeilen = ["projekte:"]
    for key, felder in eintraege.items():
        zeilen.append(f"  {key}:")
        for feld, wert in felder.items():
            if isinstance(wert, list):
                if not wert:
                    zeilen.append(f"    {feld}: []")
                else:
                    zeilen.append(f"    {feld}:")
                    zeilen += [f'      - "{v}"' for v in wert]
            else:
                zeilen.append(f'    {feld}: "{wert}"')
    return "\n".join(zeilen) + "\n"


class CatalogCheckTest(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.tmp = tempfile.TemporaryDirectory()
        # Entspricht C:\Develop\SDLC; darin liegen sdlc-plattform und die Projektordner.
        self.ws = Path(self.tmp.name)
        self.plattform = self.ws / "sdlc-plattform"
        self.datei("sdlc-plattform/observability/slo/speclab.yaml")
        self.datei("sdlc-plattform/observability/runbooks/speclab.md")
        self.datei("sdlc-plattform/observability/dashboards/sdlc-slo-speclab.json")
        self.datei(
            "sdlc-contracts/fixtures/events/valid/release-deployed.json",
            '{"event_type": "release.deployed"}',
        )
        (self.ws / "SpecLab").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def datei(self, rel, text=""):
        path = self.ws / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def pruefe(self, katalog):
        self.datei("sdlc-plattform/catalog.yaml", katalog)
        return self.mod.check(self.plattform, self.ws)

    def test_vollstaendiger_eintrag_besteht(self):
        report = self.pruefe(render({"speclab": eintrag()}))
        self.assertEqual(report.fehler, [])
        self.assertEqual(report.eintraege, 1)

    def test_fehlender_pflichtschluessel_wird_gemeldet(self):
        report = self.pruefe(render({"speclab": eintrag(entfernen=("owner",))}))
        self.assertTrue(
            any("owner" in f and "fehlt" in f for f in report.fehler), report.fehler
        )

    def test_runbook_pfad_der_nicht_existiert_wird_gemeldet(self):
        report = self.pruefe(
            render({"speclab": eintrag(runbook="observability/runbooks/gibtsnicht.md")})
        )
        self.assertTrue(
            any("observability/runbooks/gibtsnicht.md" in f for f in report.fehler),
            report.fehler,
        )

    def test_slo_pfad_der_nicht_existiert_wird_gemeldet(self):
        report = self.pruefe(
            render({"speclab": eintrag(slo="observability/slo/gibtsnicht.yaml")})
        )
        self.assertTrue(
            any("observability/slo/gibtsnicht.yaml" in f for f in report.fehler),
            report.fehler,
        )

    def test_slo_datei_ohne_katalogeintrag_wird_gemeldet(self):
        self.datei("sdlc-plattform/observability/slo/extra.yaml")
        report = self.pruefe(render({"speclab": eintrag()}))
        self.assertTrue(any("extra.yaml" in f for f in report.fehler), report.fehler)

    def test_owner_platzhalter_ist_offen_kein_fehler(self):
        report = self.pruefe(render({"speclab": eintrag(owner="zu benennen")}))
        self.assertEqual(report.fehler, [])
        self.assertTrue(any("owner" in o for o in report.offen), report.offen)

    def test_archivierter_eintrag_besteht(self):
        report = self.pruefe(render({"contextchat": eintrag(ordner="contextchat", status="archiviert")}))
        self.assertEqual(report.fehler, [])

    def test_aufruffehler_ergibt_exit_2(self):
        self.assertEqual(self.mod.main([str(self.plattform / "gibtsnicht.yaml")]), 2)


if __name__ == "__main__":
    unittest.main()
