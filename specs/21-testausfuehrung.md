# WS-21: Testausführung, Testumgebungen und Testdaten

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Crucible aufgegangen; dort liegen README und Specs (`../../Crucible/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-05 (Golden Path), WS-06 (Nachweis), WS-09 (Spec-Abdeckung), WS-12 (CI)

## Problem

WS-09 wertet Testergebnisse aus, sagt aber nicht, wo die Tests laufen, mit welchen Daten und gegen welche Umgebung. Heute laufen Integrationstests je Repo mit Testcontainers, E2E-Tests mit gemockter API, und der Golden Path mit Demo-Daten. Es gibt keine geteilte Testumgebung für Ende-zu-Ende-Läufe über mehrere Dienste, keine Regel für Testdaten (synthetisch vs. echt) und kein Ereignis, das ein Testergebnis in den Nachweis bringt. Die Prüfung vom 13.11.2026 zeigte zusätzlich, dass Tests von der lokalen Umgebung abhängen (fehlender OTLP-Collector, Fixture-Pfade, JDK-Version) und deshalb in der CI anders ausfallen können.

## Ziel

Jede Änderung durchläuft eine definierte Testkette (Unit, Dienst, Vertrag, E2E) in reproduzierbaren Umgebungen mit synthetischen Testdaten. Das Ergebnis wird als Ereignis gemeldet und belegt pro Akzeptanzkriterium, ob es grün getestet ist.

## Anforderungen

- **A-1 Teststufen.** Verbindliche Stufen je Repo: `unit` (ohne Docker), `service` (Testcontainers), `contract` (gegen `sdlc-contracts`-Fixtures), `e2e` (gegen den Compose-Stack des Golden Path). Jede Stufe ist ein eigener CI-Job mit eigenem Status.
- **A-2 Ephemere E2E-Umgebung.** `sdlc-plattform/golden-path/compose.yml` wird zur geteilten E2E-Umgebung: frische Volumes pro Lauf, keine Wiederverwendung von Entwicklerdatenbanken, Start in der CI per `docker compose up --wait`.
- **A-3 Testdaten.** Nur synthetische Daten aus versionierten Seeds (`golden-path/demo/` und Testfixtures). Echte Fall- oder Kundendaten sind ausgeschlossen, bis WS-17 freigibt. Ein Prüfskript erkennt E-Mail-Adressen und Personennamen außerhalb einer Erlaubnisliste in Fixtures.
- **A-4 Reproduzierbarkeit.** Tests dürfen nicht von lokalen Diensten abhängen, die in der CI fehlen (z. B. OTLP-Collector, feste Pfade, JDK-Version). Jedes Repo deklariert die JDK-/Node-Version an einer Stelle (Toolchain bzw. `.nvmrc`), und die CI nutzt genau diese.
- **A-5 Ereignis `test.completed`.** Nach jedem Lauf sendet die CI ein `sdlc-event/v1` mit Repo, Commit, Stufe, Anzahl grün/rot/übersprungen, Dauer und, falls vorhanden, Kriterien-Belege aus WS-09 (`criterion_id`, Testname, Status).
- **A-6 Nachweis.** Der Nachweis (WS-06) übernimmt pro Änderung den letzten `test.completed` je Stufe. Fehlt die E2E-Stufe oder ist sie rot, entsteht eine Lücke `E2E_NOT_PASSED`.
- **A-7 Flaky-Tests.** Ein Test, der im selben Commit einmal grün und einmal rot ist, wird als `flaky` markiert und in einer Liste geführt. Flaky-Tests zählen nicht als Beleg für ein kritisches Kriterium.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein Repo mit den vier Stufen
- **Wenn** die CI läuft
- **Dann** zeigt sie vier getrennte Status, und ein roter Vertragstest blockiert den Merge
- **Kritisch** ja

### AK-2
- **Gegeben** ein abgeschlossener CI-Lauf
- **Wenn** er beendet ist
- **Dann** liegt in company-mcp ein `test.completed` mit Commit, Stufe und Zählern vor

### AK-3
- **Gegeben** eine Fixture mit einer echten Personen-E-Mail-Adresse außerhalb der Erlaubnisliste
- **Wenn** das Prüfskript läuft
- **Dann** schlägt es mit Datei und Zeile fehl

### AK-4
- **Gegeben** ein Test, der von einem lokal laufenden OTLP-Collector abhängt
- **Wenn** er in der CI ohne Collector läuft
- **Dann** ist das Ergebnis dasselbe wie lokal (keine umgebungsabhängigen Log-Assertions)

## Nicht-Ziele

- Kein Lasttest-Programm (nur ein Smoke-Test der Antwortzeit im E2E-Lauf).
- Keine dauerhaft laufende gemeinsame Testumgebung mit echten Daten.

## Risiken

- **Laufzeit:** E2E-Stufe nur auf `main` und vor Release verpflichtend, auf Feature-Branches optional.
- **Doppelte Wahrheit:** Testergebnisse bleiben in der CI; das Ereignis enthält nur Zähler und Kriterien-Belege.
