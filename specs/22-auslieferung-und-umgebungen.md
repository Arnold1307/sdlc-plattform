# WS-22: Auslieferung und Umgebungen

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Slipway aufgegangen; dort liegen README und Specs (`../../Slipway/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 3 · Abhängigkeiten: WS-06 (Nachweis), WS-12 (Release, Rollback), WS-21 (Tests) · Führend: CI/CD in den Repos, Freigabe in SpecLab (Gate 3)

## Problem

Der Golden Path meldet `release.deployed` nur simuliert. WS-12 regelt Versionierung, Tags, Rollback-Skripte und Backups, aber nicht, wie eine freigegebene Version in eine Umgebung kommt, wer das freigibt und wie das Ereignis entsteht. Es gibt keine definierten Umgebungen, keine Deploy-Freigabe und keine Feature-Flags. Damit fehlt der Anker, an dem der Nachweis pro Release (WS-06) zusammengebaut wird, und die Kennzahlen zu Durchlaufzeit und Deployment-Häufigkeit (WS-07) haben keine Quelle.

## Ziel

Jede Auslieferung läuft über einen gemeinsamen Deploy-Ablauf in definierte Umgebungen, ist an die Freigabe in SpecLab (Gate 3) gebunden und erzeugt ein echtes `release.deployed`. Ein Rollback ist ein geprobter Standardvorgang.

## Anforderungen

- **A-1 Umgebungen.** Drei benannte Umgebungen je Dienst: `dev`, `staging`, `production`. Konfiguration je Umgebung liegt im Repo (ohne Geheimnisse), Geheimnisse kommen aus dem Secret-Speicher der CI bzw. der Zielplattform.
- **A-2 Gemeinsamer Deploy-Workflow.** `sdlc-plattform/.github/workflows/deploy.yml` (per `workflow_call`): Image bauen, signieren (cosign), Smoke-Test, Deploy, Health-Check, bei Fehler automatischer Rollback auf die vorige Version.
- **A-3 Freigabe.** `production` verlangt eine menschliche Freigabe. Diese ist an Gate 3 in SpecLab gebunden: Der Deploy-Job fragt den Release-Status über eine API ab und bricht ohne Gate-3-Freigabe ab. Die CI-Umgebungsfreigabe (Environment Protection) bleibt zusätzlich aktiv.
- **A-4 Ereignis `release.deployed`.** Nach erfolgreichem Health-Check sendet der Workflow `release.deployed` mit Release-Kennung, Umgebung, Commit-Bereich, enthaltenen MR/Tasks und Image-Digest. Der Golden Path ersetzt die Simulation durch diesen Aufruf gegen eine lokale `staging`-Umgebung.
- **A-5 Feature-Flags.** Minimal und konfigurationsbasiert (Datei oder Tabelle je Dienst, kein externer Dienst): Flags haben Besitzer, Ablaufdatum und erscheinen im Nachweis, wenn eine Änderung hinter einem Flag ausgeliefert wird.
- **A-6 Rollback-Probe.** Pro Quartal und vor dem ersten Produktiv-Release wird ein Rollback in `staging` geprobt; das Protokoll liegt im Repo und erzeugt `release.rolled_back`.
- **A-7 Kennzahlen.** Deployment-Häufigkeit, Durchlaufzeit Commit → Produktion und Änderungsfehlerrate werden aus den Ereignissen berechnet (Erweiterung WS-07).

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine Version ohne Gate-3-Freigabe in SpecLab
- **Wenn** der Deploy nach `production` gestartet wird
- **Dann** bricht der Workflow vor dem Deploy ab und nennt den fehlenden Freigabeschritt
- **Kritisch** ja

### AK-2
- **Gegeben** ein erfolgreicher Deploy nach `staging`
- **Wenn** der Health-Check grün ist
- **Dann** liegt in company-mcp genau ein `release.deployed` mit Image-Digest vor, und der Nachweis lässt sich bauen

### AK-3
- **Gegeben** ein Deploy, dessen Health-Check fehlschlägt
- **Wenn** der Workflow den Fehler erkennt
- **Dann** läuft wieder die vorige Version, und es entsteht `release.rolled_back` statt `release.deployed`

### AK-4
- **Gegeben** der Golden Path läuft gegen die lokale `staging`-Umgebung
- **Wenn** Schritt `release` ausgeführt wird
- **Dann** meldet das Protokoll `release.deployed: accepted` ohne den Zusatz `simulated`

## Nicht-Ziele

- Keine Auswahl einer Zielplattform (Kubernetes, VM, PaaS) in diesem Workstream; der Workflow kapselt den eigentlichen Deploy-Schritt.
- Kein externer Feature-Flag-Dienst.

## Risiken

- **Zielplattform fehlt:** Bis sie entschieden ist, gilt `staging` = lokaler Compose-Stack. Das ist ausdrücklich kein Produktionsnachweis.
- **Signatur und Schlüssel:** cosign-Schlüssel gehören in den Secret-Speicher; keine Schlüssel im Repo.
