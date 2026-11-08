# WS-12 Betriebsreife – Aufgaben

Spec: `specs/12-betriebsreife.md`. T1–T4 sind Sofortmaßnahmen ohne Code; Push und Remote-Anlage **nur nach ausdrücklicher Freigabe durch den Nutzer**.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Vor dem Push je Repo Build und Tests laufen lassen (laut `PROJEKTSTATUS.md` nur Prüfstand neu getestet) | alle Repos | Testausgabe je Repo im Statusdokument | A-1 |
| T2 | Remotes für KANON und company-brain anlegen; ausstehende Commits pushen (ACTOR 5, Pontix 5, SpecLab 7, company-mcp 12, contextchat 15, openwiki 3) | alle Repos | AK-1 | A-1, AK-1 |
| T3 | company-skill-path: Upstream setzen, PR nach `main` | company-skill-path | PR gemergt | A-2 |
| T4 | `sdlc-plattform` als Git-Repo; `PROJEKTSTATUS.md`, `VERBESSERUNGSPLAN.md`, `Projektuebersicht.docx` hierher verschieben, Verweise anpassen | `sdlc-plattform/` | `git log` zeigt die Dateien | A-3 |
| T5 | CI für company-skill-path und KANON (Backend `mvn verify`, Frontend Lint/Build/Test) | `.github/workflows/ci.yml` | erster Lauf grün | A-4 |
| T6 | Wiederverwendbarer Security-Workflow; Aufruf in allen Repos | `sdlc-plattform/.github/workflows/security.yml`, je Repo `security.yml` | AK-2 mit Test-PR (Dummy-Schlüssel) | A-5, AK-2 |
| T7 | Renovate-Konfiguration (gruppiert, wöchentlich) | je Repo `renovate.json` | erster Renovate-PR | A-6 |
| T8 | ai-learning auf Spring Boot 4.1.x (Konfigurationsnamen, Security-DSL, Testcontainers) | ai-learning `backend` | `mvn verify` grün | A-7 |
| T9 | company-brain npm-Peer-Konflikt auflösen | company-brain `frontend/package.json` | `npm ci` ohne Flag | A-7 |
| T10 | Release-Workflow-Vorlage (Image, Digest, SBOM, cosign, Ereignis `release.deployed`) und in SpecLab, ACTOR, company-mcp, openwiki einbauen | `sdlc-plattform/.github/workflows/release.yml` (`workflow_call`) | Tag `v…-rc1` erzeugt signiertes Image | A-8, A-9 |
| T11 | PR-Template mit Expand/Contract-Checkliste in allen Repos mit Datenbank | je Repo `.github/pull_request_template.md` | Review | A-10 |
| T12 | Rollback-Anleitung je Dienst + Probe im Golden Path | `sdlc-plattform/betrieb/ROLLBACK.md`, `golden-path/steps/rollback.py` | AK-3 | A-11, AK-3 |
| T13 | Health/Readiness in allen Diensten prüfen und ergänzen | jeweilige Repos | `curl …/actuator/health/readiness` = UP | A-12 |
| T14 | Backup-Skript und Wiederherstellungsprobe | `sdlc-plattform/betrieb/backup/` | AK-4 mit Protokoll | A-13, AK-4 |
| T15 | Bereitschaftsregel und Aufbewahrungsübersicht | `sdlc-plattform/betrieb/BEREITSCHAFT.md`, `AUFBEWAHRUNG.md` | Review | A-14, A-15 |
