# SDLC Integration und Abnahme Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Die vorhandenen Workstreams zu einem reproduzierbaren Ablauf mit überprüfbaren Ergebnissen verbinden und offene Aufgaben anhand tatsächlicher Nachweise dokumentieren.

**Architecture:** Die Produktgrenzen aus ADR-001 bis ADR-004 und die angenommene Reihenfolge WS-18 bleiben verbindlich. Fehlende Funktionen werden im zuständigen Produkt implementiert; neue Pakete entstehen nur für ausdrücklich gemeinsam genutzte Verträge, Sicherheit oder UI. Vorhandene lokale Änderungen sind Teil des zu prüfenden Integrationsstands.

**Tech Stack:** Bestehende Java/Spring-, Python-, React/Angular- und OpenTelemetry-Komponenten; Docker Compose für lokale Integration. Keine Framework-Migration als Voraussetzung.

**Spec:** `specs/18-schnitt-und-reihenfolge.md`, `specs/19-abnahme-und-bedienqualitaet.md` und die dort referenzierten Workstreams.

## Global Constraints

- Bestehende lokale Änderungen erhalten; keine fremden Änderungen zurücksetzen oder ungeprüft committen.
- Datenbankhistorien nicht mit `repair` ändern und bestehende Volumes nicht löschen.
- Fehlende externe Freigaben, echte Falldaten, Entra-Konfiguration und Produktionsnachweise nicht durch Demo-Daten ersetzen.
- Implementierung, Unit-Test, Dienstetest, E2E und veröffentlichte CI getrennt ausweisen.
- Neue Produktideen, ein zweites Budget und parallele Skill-Quellen vermeiden.
- Tests für neue Funktionen und Fehler zuerst ausführen und erwartete Fehler belegen.

## Review Focus

- Lokale Maven-Caches dürfen falsch etikettierte Vertragsbibliotheken nicht als reproduzierbaren Build erscheinen lassen.
- Ein SSE-Client erhält Daten vor Streamende; Abbruch und fehlende Usage dürfen keine kostenlosen erfolgreichen Aufrufe vortäuschen.
- Ein Health-Span oder ähnlich benannter Dienst darf eine fehlende fachliche Übergabe nicht ersetzen.
- Ein erneuter Demo-Lauf darf keine beliebigen Verzeichnisse entfernen oder Datenbanken zurücksetzen.
- Ein Nachweis ohne reale menschliche Freigabe oder mit simuliertem Deployment bleibt ausdrücklich unvollständig.

## Task 1 Vertragskonsumenten und CI reproduzierbar machen

**Files:** ACTOR/SpecLab/ai-learning `backend/pom.xml`, Pipeline `pyproject.toml`, Konsumenten-Vertragstests und zugehörige Backend-CI.

**Interfaces:** `de.sdlc:sdlc-contracts:2.0.0`, Python `sdlc-contracts>=2,<3`, `FactorySpec.ticketPlan()` und gemeinsame Fixtures.

- [ ] Deklarierte Versionen gegen den echten Quellstand und den Tag `v1.0.0` prüfen; Cache-Abweichung dokumentieren.
- [ ] Konsumentenfälle für gültigen Ticket-Plan und fehlerhafte AK-Zuordnung/Zyklus ausführen; fehlendes Verhalten zuerst als Test zeigen.
- [ ] Versionen und CI-Quellen auf exakt nachvollziehbare Version/Commit ausrichten; vorhandene Flyway-Prüfungen erhalten.
- [ ] Java-/Python-Verträge und betroffene Konsumenten erneut prüfen; verbleibende Deployment-Abhängigkeiten benennen.

## Task 2 Gateway Streaming und Abrechnung korrigieren

**Files:** company-mcp `gateway/ProviderClient.java`, `GatewayService.java` und fokussierte Gateway-Tests.

**Interfaces:** bestehende OpenAI-SSE-Payloads, `LedgerWriter`, `BudgetGuard`, `GatewayCallContext`.

- [ ] Tests für verzögerte Chunks, geteiltes UTF-8, Usage, Abbruch und Fehler/Fallback nach partieller Ausgabe schreiben und rot ausführen.
- [ ] SSE inkrementell dekodieren; Ledger und Budget bei Abschluss/Fehler/Abbruch konsistent behandeln.
- [ ] Dockerfreie Regressionstests und echte `GatewayEndpointsTest`-/Controller-Integration ausführen.
- [ ] Modelltarife, Provider-Authentisierung und Test-Alias-Schutz gegen die Spec abgleichen; fehlende Produktfunktionen separat ausweisen.

## Task 3 Pontix Navigation und Rollenverträge absichern

**Files:** Pontix `platform-frontend/src/components/Navbar.test.tsx`, `src/utils/roles.test.ts` und gegebenenfalls zugehörige Verhaltensregression.

**Interfaces:** bestehender Tab `feedback`, dokumentierte Rollenmatrix und Feedback-Formular.

- [ ] Die zwei reproduzierten Fehler gegen die eingeführte Feedback-Funktion prüfen.
- [ ] Vollständige Navigation und tatsächlichen Zugriff je Rolle testen; keine Funktion entfernen, um alte Erwartungen zu erfüllen.
- [ ] Gesamte Frontend-Suite und Produktionsbuild ausführen.

## Task 4 Golden Path und Trace-Abnahme vervollständigen

**Files:** `golden-path/steps/review.py`, `steps/trace.py`, `run.py`, Tests, Compose, `.github/workflows/golden-path.yml`; Pipeline-Telemetrie aus dem vorhandenen lokalen `main`.

**Interfaces:** `TRACEPARENT`, OTLP-Export, Tempo `/api/traces/{traceId}`, `factory-spec/v1`, ACTOR-Receipt, Alt-Wiki `spec_ref`.

- [ ] Tests für Quellpfade, sichere Demo-Arbeitsverzeichnisse, Trace-Weitergabe und vollständige Standardausführung ergänzen und rot ausführen.
- [ ] Bereits implementierte Pipeline-Telemetrie/Replays gezielt mit dem aktuellen Checkout integrieren; keinen Branchwechsel erzwingen.
- [ ] Fehlende Propagation, falsche Python-Quellpfade und unvollständigen CI-Lauf korrigieren.
- [ ] Docker-Stack ohne Volume-Reset starten, echte SpecLab-Freigabe bis Wiki zweimal durchlaufen und Tempo prüfen.
- [ ] Ausgeführte Commits, schmutzige Arbeitsbäume, Trace-ID, Befehle und Artefakte dokumentieren; CI-Erfolg erst nach tatsächlichem Lauf behaupten.

## Task 5 Release-Nachweis gemäß WS-06

**Files:** sdlc-contracts `schemas/`, `fixtures/evidence/`, Python-Verifikation; company-mcp `evidence/`; Absender und Golden-Path-Schritt.

**Interfaces:** `sdlc-event/v1`, `sdlc-receipt/v1`, `sdlc-evidence/v1`, `POST /api/v1/events`, Evidence-API laut WS-06.

- [ ] Bestehende Ereignisse und Berechtigungen erfassen; WS-06 in getrennte Aufgaben für Vertrag, Speicherung, Zusammenbau, Absender und Anzeige konkretisieren.
- [ ] Gemeinsame vollständige/unvollständige Fixtures, Hash-/Ketten-/Manipulationstests erstellen.
- [ ] Idempotenten Ereignisspeicher und unveränderliche Nachweisrevisionen mit Lückenregeln im Host-Produkt implementieren.
- [ ] JSON/HTML/PDF und Rechteprüfung, Python-Verifikation sowie Golden-Path-Anbindung prüfen.
- [ ] Keine Simulation als produktive Freigabe ausgeben; fehlende Stationen werden Lücken im Nachweis.

## Task 6 Übrige Workstreams systematisch nachziehen

Diese Reihenfolge verhindert, dass noch nicht nachgewiesene Integrationen durch weitere Oberflächen verdeckt werden. Je Bereich wird vor der Implementierung die bestehende Aufgabenliste anhand des aktuellen Codes konkretisiert.

| Bereich | Nächster konkreter Lieferumfang | Voraussetzung / echte externe Abnahme |
|---|---|---|
| WS-01/15 | Konsumenten und Ticket-Plan einschließlich gemeinsamer Fixtures | Task 1 |
| WS-02/05/19 | Trace, Migrationen, responsive Navigation und Belege | Tasks 2–4; Upgrade zusätzlich mit repräsentativem DB-Snapshot |
| WS-03 | Test-Alias, Provider-Vertrag, ein Consumer, Registry-Ereignis und Lastmessung | Gateway-Dienstetests; echte Schlüssel erst beim freigegebenen Anbieter |
| WS-04 | gemeinsamer Resource-Server-Vertrag, Mock-OIDC und App-Rollen | Entra-ADR; Live-Mandant/Administrator für produktive Anmeldung |
| WS-06 | Nachweis pro Release im bestehenden company-mcp | Task 5 |
| WS-07 | synthetische Metrikfixtures, Teamgrenze >=5, Ausgangswert-/Berichtsskripte | Ereignisspeicher; betriebliche Freigabe vor Realdaten |
| WS-08/16 | Herkunft/Bundle-Erhaltung, dann Skill-Migration und Schreibgrenzen | Herkunft vor Abschaltung bestehender APIs; Datenkopie für Migrationsprobe |
| WS-09 | reale Testresultate und Kriterientabelle statt bloßer Verweiszählung | gemeinsame Berichtsverträge und Golden Path |
| WS-10 | Incident-Vertrag und Runbook, danach ein Adapter | gewähltes Incident-Werkzeug und Signaturkonfiguration |
| WS-11/14/17 | synthetische Replays/Regression, Export sperren ohne Freigabe | angenommener Daten-ADR und Rechte für echte Fälle erforderlich |
| WS-12 | CI/Secret-Scan, Rollback-/Backup-Werkzeuge, Restore-Probe | lokale Docker-Probe; keine Produktionssicherung ohne Zielkonfiguration |
| WS-13 | Bestandsaufnahme; `sdlc-ui` nur für gemeinsame Tokens/App-Leiste | WS-06 AK-1 und bestehender Frontend-ADR; keine Angular-Migration |

- [ ] Pro Bereich aktuelle Implementierung, Test, Nachweis und Blocker abgleichen.
- [ ] Tatsächlich fehlende technische Bausteine im zuständigen Repo ergänzen und testen.
- [ ] Neue Projekte nur für die spezifizierten gemeinsamen Pakete anlegen; keine Attrappen für externe Systeme.

## Task 7 Gesamtprüfung und Dokumentation

**Files:** `README.md`, `PROJEKTSTATUS.md`, `VERBESSERUNGSPLAN.md`, betroffene `tasks/`, `observability/NACHWEIS.md`, projektspezifische CHANGELOG/TODO.

- [ ] Frontend-Suites, betroffene Backend-Suites, Python-Suites, Compose und Golden Path ausführen; vollständige Fehlerausgaben aufbewahren.
- [ ] Änderungen mit frischem Review prüfen; wichtige Befunde mit Regressionstest korrigieren.
- [ ] Erledigt-Angaben an Nachweise binden, alte Stände als historisch kennzeichnen und neue Lücken aufnehmen.
- [ ] Abschließend tatsächliche Ergebnisse und verbleibende fachliche/externe Entscheidungen berichten.

## Ausführungsnotizen

- 13.11.2026: Baseline Python-Verträge 63, Java-Verträge 56, Prüfstand 305 (+53 Subtests), Golden-Path-Unit-Tests 12 grün. SpecLab-Frontend 238, ACTOR 55, KANON 39, ContextChat 18 grün; Pontix 524 grün/2 rot. Unterbrochene weitere Läufe sind keine Nachweise.
- 13.11.2026: Docker Desktop wurde gestartet; Daemon 29.9.3 erreichbar. Frühere Aussagen zur fehlenden lokalen Docker-Umgebung sind für folgende Läufe neu zu prüfen.
- Entscheidung: Arbeit in den bestehenden Checkouts, damit die bereits vorhandenen Integrationsänderungen nicht verloren gehen. Getrennte Agenten bearbeiten disjunkte Dateien; kein Push, keine Veröffentlichung und keine Datenbankreparatur als Teil lokaler Prüfungen.

## Ausführungsnotiz 13.11.2026, Pontix Task 3

- Frontend-Suite 533/533 und Produktionsbuild grün. Rollenmatrix gegen SecurityConfig geprüft. Keine Änderung an Funktionen nötig.
