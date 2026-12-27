# Skripte in sdlc-plattform/scripts

Alle Aufrufe aus dem Ordner `sdlc-plattform`. Tests für die Python-Skripte:

```bash
python -m unittest discover -s scripts/tests -v
```

Stand 13.11.2026: 59 Tests. Die Skripte für den Observability-Stack stehen in `observability/README.md`.

| Skript | Zweck | Aufruf | Tests |
|---|---|---|---|
| `adr-register.py` | Erzeugt `adr/REGISTER.md` aus den ADR-Dateien `ADR-NNN-*.md` (WS-20 T6) | `python scripts/adr-register.py [--dir <ordner>] [--output <datei>]` | `test_adr_register.py` (11) |
| `build-projektuebersicht.js` | Erzeugt `Projektuebersicht.docx` aus `PROJEKTUEBERSICHT.md` (Node, Paket `docx`) | `node scripts/build-projektuebersicht.js <eingabe.md> <ausgabe.docx>` | keine (Node-Skript ohne Test) |
| `catalog-check.py` | Prüft den Dienstkatalog `catalog.yaml` mit eigenem engen YAML-Parser | `python scripts/catalog-check.py [pfad/zur/catalog.yaml]` | `test_catalog_check.py` (7) |
| `check-fixtures.py` | Findet echte E-Mail-Adressen in Testdaten; erlaubt sind nur reservierte Beispiel-Domains (WS-21 T5) | `python scripts/check-fixtures.py <pfad> [<pfad> ...]` | `test_check_fixtures.py` (4) |
| `check-workflows.py` | Prüft `.github/workflows`: `workflow_call`, feste Versionen, Klartext-Geheimnisse, Ereignisse `test.completed` und `release.*` (WS-12 T3, WS-21 T6, WS-22 T4) | `python scripts/check-workflows.py [--dir <verzeichnis>]` | `test_check_workflows.py` (20) |
| `event-registry-check.py` | Prüft `docs/event-registry.md` gegen Fixtures und Payload-Schemas | `python scripts/event-registry-check.py [--register <datei>] [--root <wurzel>]` | `test_event_registry.py` (14) |
| `flaky-detect.py` | Erkennt flaky Tests aus JUnit-XML mehrerer Läufe desselben Commits (WS-21 T8) | `python scripts/flaky-detect.py <bericht-oder-ordner> [...] [--out flaky.md]` | `test_flaky_detect.py` (8) |
| `deploy/vps/deploy-release.sh` | Prüft sechs GHCR-Digests, speichert den letzten erfolgreichen Image-Stand, prüft alle vier öffentlichen Anwendungen und versucht bei Fehlern einen Rollback | `deploy/vps/deploy-release.sh deploy --env-file .env ...` oder `deploy/vps/deploy-release.sh rollback --env-file .env` | `test_vps_deploy_adapter.py` (11) |

Exit-Codes: `catalog-check.py`, `check-fixtures.py`, `check-workflows.py` und `event-registry-check.py` geben 0 ohne Befund, 1 bei Befund und 2 bei Aufruf- oder Lesefehler zurück. `flaky-detect.py` gibt bei Funden 0 zurück (die Liste steht im Bericht) und 2 bei fehlenden oder ungültigen Berichten. `check-workflows.py` braucht `node` und das Paket `js-yaml` (Pfad über `SDLC_JS_YAML`, Standard liegt im SpecLab-Checkout).
