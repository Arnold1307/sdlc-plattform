# WS-09 Spec-Abdeckung – Aufgaben

Spec: `specs/09-spec-abdeckung.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | SpecLab: Feld `critical` an Szenarien (Flyway nächste Nummer, aktuell `V26`), Oberfläche Schalter, Renderer-Zeile `- **Kritisch** ja` | SpecLab `spec/`, `frontend/src/features/spec/` | Renderer-Test; `FactorySpecContractTest` (WS-01 T6) mit kritischem Szenario; AK-4 mit Pipeline-Parser | A-1, AK-4 |
| T2 | Prüfstand: Verweis-Erkennung nach A-2 (Annotationen/Marker/Titel vs. Kommentar) | `Pipeline/src/pruefstand/spec_coverage.py` | pytest je Konvention; AK-2 | A-2, AK-2 |
| T3 | Repo-weite Suche mit konfigurierbaren Mustern, Grenze für Dateianzahl/Größe | `spec_coverage.py`, CLI-Option `--tests-glob` in `change_cli.py` | AK-1 mit Fixture-Repo (Test nicht im Diff) | A-3, AK-1 |
| T4 | JUnit-XML einlesen (`--test-results`, mehrere Dateien), Statuslogik | `Pipeline/src/pruefstand/test_results.py` | AK-3; Fixture mit `failure`- und `skipped`-Einträgen | A-4, AK-3 |
| T5 | Befundregeln und Bericht `criteria_coverage[]`; Schema in `sdlc-contracts` additiv erweitern | Pipeline, `sdlc-contracts/schemas/report.schema.json` | Schematest; Befund „hoch“ bei kritisch ≠ belegt | A-5, A-6 |
| T6 | `pytest`-Marker `criterion` registrieren und Konventionen dokumentieren (Vorlage für alle Repos) | `sdlc-contracts/docs/kriterien-verweise.md` | Review | A-2 |
| T7 | ACTOR: Kriterientabelle an der Aufgabe aus dem Handoff-Bericht | ACTOR `frontend`, `backend` | Komponententest | A-7 |
| T8 | Golden-Path-Demo-Repo nutzt die Konventionen; Lauf prüft `criteria_coverage` | `sdlc-plattform/golden-path/` | Golden Path grün | A-7 |
