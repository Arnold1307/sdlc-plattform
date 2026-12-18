# WS-12: Betriebsreife – Release, Rollback, Sicherheitsscans, CI

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in die Projekte Foundry (CI, Release-Bau), Aegis (Scans, Abhängigkeits-Updates), Slipway (Rollback, Expand/Contract) und Sentinel (Health, Backup, Bereitschaft) aufgegangen; dort liegen jeweils README und Specs (`../../<Projekt>/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 1 (Sofortmaßnahmen sofort, Rest parallel) · Abhängigkeiten: keine

## Ausgangslage (geprüft am 08.11.2026)

| Repo | Branch | Lokale Commits nicht gepusht | Remote | CI |
|---|---|---|---|---|
| ACTOR | main | 5 | origin | GitHub Actions |
| KANON | master | – | **kein Remote** | **keine** |
| Pipeline | main | 0 | origin | GitHub + GitLab |
| Pontix | main | 5 | origin | GitHub (ci, deploy) |
| SpecLab | main | 7 | origin | GitHub |
| ai-learning | main | 0 | origin | GitHub |
| company-brain | main | – | **kein Remote** | GitLab-CI-Datei |
| company-mcp | master | 12 | origin | GitHub |
| company-skill-path | feat/user-access-and-admin-bootstrap | kein Upstream-Branch | origin | **keine** |
| contextchat | main | 15 | origin | GitHub |
| Alt-Wiki | main | 3 | fork | GitHub |

Weitere Befunde: ai-learning auf Spring Boot 3.5.16, alle anderen Java-Dienste auf 4.1.x. Kein gemeinsamer Release- oder Rollback-Prozess, kein Incident-Prozess, Sicherheitsscans nur in Pipeline (`pruefstand-sbom`, `security/`). company-brain hat ein offenes npm-Peer-Problem (`--legacy-peer-deps`). Workspace-Dokumente (`PROJEKTSTATUS.md` usw.) sind nicht versioniert.

## Ziel

Jedes Repo hat gesicherten Code, CI mit Tests und Sicherheitsscans, einen einheitlichen Release-Ablauf mit Rollback und eine geprobte Datensicherung.

## Anforderungen

### Sofort (Sicherung)
- **A-1** Jedes Repo hat einen Remote; alle lokalen Commits sind gepusht (nach Freigabe durch den Nutzer). KANON und company-brain bekommen ein Remote.
- **A-2** company-skill-path: Feature-Branch per PR nach `main`.
- **A-3** Workspace-Dokumente im Repo `sdlc-plattform` versioniert (Entscheidung E7).

### CI und Scans
- **A-4** Jedes Repo hat CI mit Build, Tests, Lint. company-skill-path und KANON bekommen eine.
- **A-5** Wiederverwendbarer Workflow `sdlc-plattform/.github/workflows/security.yml` (per `workflow_call`): Gitleaks (Secrets), Trivy (Abhängigkeiten und Container-Images, bricht bei `CRITICAL` mit vorhandenem Fix ab), Semgrep (SAST, Regelsatz `p/java`, `p/typescript`, `p/python`), CycloneDX-SBOM als Artefakt. Jedes Repo ruft ihn auf.
- **A-6** Dependabot oder Renovate in allen Repos, wöchentlich gruppiert.
- **A-7** ai-learning auf Spring Boot 4.1.x; company-brain npm-Peer-Problem gelöst (kein `--legacy-peer-deps`).

### Release und Rollback
- **A-8** Versionierung SemVer, Tag `vX.Y.Z`, CHANGELOG nach „Keep a Changelog“ (die meisten Repos haben es schon).
- **A-9** Release-Workflow je Dienst: Container-Image mit Tag = Version und Digest, SBOM angehängt, Image signiert (cosign), Ereignis `release.deployed` (für WS-06) beim Deploy.
- **A-10** Datenbankänderungen nach Expand/Contract: Eine Version darf nur Spalten/Tabellen hinzufügen oder entfernen, die die **vorige** Version nicht mehr braucht. Damit ist Rollback = vorheriges Image ohne Datenbank-Rückbau. Prüfung als Checkliste im PR-Template.
- **A-11** Rollback-Anleitung je Dienst (ein Befehl je Dienst) und einmal im Golden-Path-Compose geprobt.

### Betrieb
- **A-12** Health- und Readiness-Endpunkte in allen Diensten (SpecLab hat sie; Rest prüfen).
- **A-13** Backup/Restore: tägliche Postgres-Sicherung, monatliche Wiederherstellungsprobe mit Protokoll.
- **A-14** Incident-Runbook (gemeinsam mit WS-10 T1) und Bereitschaftsregel (wer, wann, Erreichbarkeit).
- **A-15** Datenaufbewahrung je Dienst dokumentiert (SpecLab hat einen `RetentionJob`; als Vorlage).

## Akzeptanzkriterien

### AK-1
- **Gegeben** alle elf Repos
- **Wenn** `git status -sb` in jedem läuft
- **Dann** gibt es keine nicht gepushten Commits und jedes Repo hat ein Remote

### AK-2
- **Gegeben** ein PR, der ein Geheimnis im Klartext hinzufügt
- **Wenn** die CI läuft
- **Dann** schlägt der Security-Job fehl

### AK-3
- **Gegeben** Version n+1 eines Dienstes läuft im Golden-Path-Compose
- **Wenn** auf Version n zurückgerollt wird
- **Dann** startet n ohne Datenbankfehler und der Golden-Path-Lauf ist grün

### AK-4
- **Gegeben** eine Sicherung von gestern
- **Wenn** die Wiederherstellungsprobe läuft
- **Dann** startet der Dienst mit den wiederhergestellten Daten, und das Protokoll nennt Dauer und Datenstand

## Nicht-Ziele

- Keine Auswahl der Zielplattform (Kubernetes vs. VM) – kein Dienst hat ein Helm-Chart (das einzige gehörte zum entfernten Pontix); Entscheidung bei Bedarf als eigenes ADR.
