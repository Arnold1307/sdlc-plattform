# WS-21 Testausführung, Testumgebungen und Testdaten – Aufgaben

Spec: `specs/21-testausfuehrung.md` · Status: T1, T2, T3, T5, T7, T8 erledigt (lokal), übrige (T4, T6 CI-Abnahme) geplant.

**Nachweis 26.11.2026:**
- **T3 & T2 abgeschlossen (lokal, alle 9 Repos):**
  - **Maven Enforcer (`maven-enforcer-plugin:3.7.0`, `enforce-toolchain`):** In allen 8 Maven-POMs einheitlich konfiguriert — `Pontix` und `company-brain` erzwingen JDK `[25,)` + Maven `[3.9.0,)`; `ACTOR`, `ai-learning`, `company-mcp`, `SpecLab`, `sdlc-contracts/java` und `sdlc-contracts/java-outbox` erzwingen JDK `[21,)` + Maven `[3.9.0,)`. Alle 8 POMs bestehen `mvn -B validate` lokal unter JDK 25 / Maven 3.9.
  - **Node.js (`.nvmrc` + `package.json` `engines` + CI `node-version-file`):** `.nvmrc` (`24` in `ACTOR`, `company-brain`, `company-mcp`, `Pontix`, `SpecLab`; `22` in `ai-learning` passend zum `node:22-alpine`-Dockerfile), `"engines": { "node": ... }` in allen 7 `package.json` und `node-version-file: .nvmrc` in allen Frontend-/MCP-Workflows.
  - **Python (`.python-version`):** `3.12` in `Pipeline`, `sdlc-contracts` und `sdlc-plattform`.
- **T7 erledigt (lokal):** `E2E_NOT_PASSED` in `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json` ergänzt (`pytest` 226 + 42 grün); `company-mcp` `EvidenceBuilder` + `EvidenceService` übernehmen `test.completed` (inkl. bestandener `criteria_evidence`, ohne `flaky`/`skipped`/`failed`) und erzeugen `E2E_NOT_PASSED` bei fehlender oder roter E2E-Stufe (`EvidenceBuilderTest` 18/18, Evidence-ITs grün).
- **T2 erweitert (lokal):** `sdlc-contracts/python/pyproject.toml` bündelt `fixtures/` ins Paket; `Pipeline/tests/test_spec_markdown.py` löst Fixtures per `importlib.resources` auf, wenn `SDLC_CONTRACTS_FIXTURES` und Schwesterverzeichnis fehlen (21/21 grün).

**Nachweisgrenze 14.11.2026:** Die Workflow-Datei für vier Teststufen ist vorhanden, wurde aber nicht in CI abgenommen. T5 und T8 sind lokale Skripte; CI-Einbindung und die Wiederholung/Commit-Zuordnung für Flaky-Tests bleiben offen. Die nachfolgenden Testzahlen sind datierte Läufe und wurden bei dieser Statuskorrektur nicht neu ausgeführt.

**T1 erledigt (lokal):** `.github/workflows/test-stages.yml` mit den Jobs `unit`, `service`, `contract`, `e2e`; Befehle kommen als Eingaben, die Repos verdrahten sie selbst. Nicht gelaufen (nur Datei und YAML-Prüfung).
**T8 erledigt (lokal):** `scripts/flaky-detect.py`, 8 Tests grün (zuerst rot). Offen: der zweite Lauf bei Rot ist nicht in `test-stages.yml` verdrahtet; das Skript prüft nicht selbst, dass alle Berichte vom selben Commit stammen.
**T2 teilweise:** SpecLab-Log-Assertions korrigiert (`WorkflowEventListenerTest`, volle Suite 743/0). Pipeline (`SDLC_CONTRACTS_FIXTURES`) und Pontix (JDK 25) noch nicht bereinigt. Erste Befunde aus der Prüfung vom 13.11.2026 sind die Ausgangslage für T2.

**T5 erledigt 13.11.2026:** `scripts/check-fixtures.py` mit Tests `scripts/tests/test_check_fixtures.py` (4, zuerst rot, dann grün; `python -m unittest discover -s tests` in `scripts/`). Erlaubt nur reservierte Beispiel-Domains. Der Scan über `sdlc-contracts/fixtures` und `golden-path/demo` fand eine echte Adresse in `fixtures/events/valid/spec-approved.json`; ersetzt durch `freigabe@example.org`, Java- und Python-Vertragstests danach grün. Offen: Einbindung in die CI (T1).

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Teststufen `unit`, `service`, `contract`, `e2e` als getrennte CI-Jobs definieren (wiederverwendbarer Workflow) | `sdlc-plattform/.github/workflows/test-stages.yml`, je Repo `ci.yml` | CI zeigt vier Status | A-1, AK-1 |
| T2 | Umgebungsabhängige Tests beseitigen: OTLP-Log-Assertions (SpecLab `WorkflowEventListenerTest`, erledigt lokal), Fixture-Pfade (Pipeline `SDLC_CONTRACTS_FIXTURES`), JDK-Version (Pontix braucht 25, `JAVA_HOME` zeigt auf 21) | SpecLab, Pipeline, Pontix | Suite lokal und in CI gleich | A-4, AK-4 |
| T3 | Toolchain-Deklaration je Repo (Maven Toolchains bzw. `.nvmrc`/`engines`), CI liest sie | alle Repos | CI-Lauf nutzt deklarierte Version | A-4 |
| T4 | Golden-Path-Compose als ephemere E2E-Umgebung in der CI (`up --wait`, frische Volumes) | `sdlc-plattform/golden-path/compose.yml`, `.github/workflows/golden-path.yml` | CI-Lauf grün | A-2 |
| T5 | Prüfskript für personenbezogene Daten in Fixtures mit Erlaubnisliste | `sdlc-plattform/scripts/check-fixtures.py` | pytest; AK-3 | A-3, AK-3 |
| T6 | Ereignis `test.completed` (Schema-Beispiel, Fixture) und Sender im Workflow | `sdlc-contracts/fixtures/events/`, `sdlc-plattform/.github/workflows/` | Ereignis liegt in company-mcp | A-5, AK-2 |
| T7 | Nachweis übernimmt `test.completed`, Lücke `E2E_NOT_PASSED` | company-mcp `evidence/` | Builder-Test | A-6 |
| T8 | Flaky-Erkennung (zweiter Lauf bei Rot, Liste `flaky.md`) | `sdlc-plattform/.github/workflows/` | Testfall mit absichtlich wackelndem Test | A-7 |
