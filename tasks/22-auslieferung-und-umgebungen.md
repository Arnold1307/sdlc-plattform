# WS-22 Auslieferung und Umgebungen – Aufgaben

Spec: `specs/22-auslieferung-und-umgebungen.md` · Status: T1/T2/T3/T4/T7 als Artefakte/Code vorhanden; `staging` ist der lokale Golden-Path-Compose-Stack. Echter Deploy, Rollback und Produktionsreife sind nicht belegt.

**Stand 29.12.2026:** PR [#21](https://github.com/Arnold1307/sdlc-plattform/pull/21) (Provenienz-/SBOM-Gate vor `prod`-Deploy) wurde am 29.12.2026 auf `main` gemergt (`1d1be7f`); `chain-demo/run.py` wurde auf das neue Slipway-`gate3_ref`/`--gate3-api`-Format umgestellt (lokal grün). Ein echter VPS-Rollout und `deploy-command` stehen weiterhin aus.

**Stand 27.12.2026:** Der wiederverwendbare Workflow trennt `gate3-ref` von der SemVer, verweigert `prod` auf ungeschützten Refs und verlangt für `prod` einen Foundry-Artefakt-Digest. Vor Signatur, Smoke-Test und Deploy prüft er SLSA-Provenance und CycloneDX-SBOM gegen den festgelegten Foundry-Workflow, dessen Commit sowie Quell-Ref und -Commit. Ein künftiger Aufrufer muss `attestations: read` erlauben. `prod`-Environments mit geschützten Branches, erforderlichem Reviewer und deaktiviertem Admin-Bypass sind in den vier Service-Repositories eingerichtet. Der VPS-Adapter speichert den letzten erfolgreichen Digest-Satz, prüft alle vier öffentlichen Anwendungen und versucht bei Fehlern einen Rollback auf die vorherige Map. Es gibt noch keinen aufrufenden Service-Workflow und kein live verifiziertes Artefakt; das `deploy-command` bleibt ein absichtlicher Platzhalter, bis Builder-Aufruf, VPS-Aufruf und Slipway-Nachweiskette verbunden sind. Secrets, SSH-Zielparameter, echter Rollout und Rollback-Probe bleiben offen.

**Nachweis 26.11.2026 (T3 lokal erledigt):** `SpecLab` stellt `GET /api/releases/{version}/gates/3` (`ReleaseGateController` / `ReleaseService.gate3Status`) bereit und liefert `{"status": "approved" | "pending", "gate": 3, ...}` bzw. 404 bei unbekannter Referenz (`ReleaseRepositoryTest`, `ReleaseGateControllerTest`, `ModularityTest` 9/9 grün). Der Workflow übergibt dafür `gate3-ref` (WorkItem-Key, UUID oder Merge-Commit-SHA) getrennt von der semantischen Release-Version; `SPECLAB_RELEASE_API` verwendet `https://<speclab>/api`.

**Aktueller Stand 14.11.2026:** `.github/workflows/deploy.yml` enthält die Release-/Rollback-Ereignissender; der Golden Path kann im Modus `staging` ein `release.deployed` senden. In `deploy/environments/staging.yaml` ist der lokale Stack unter `http://localhost:8081` beschrieben. Ein GitHub-hosted Runner würde `localhost` auf sich selbst auflösen; die lokale URL ist dort nicht als Host-Staging erreichbar. Der wiederverwendbare Workflow hat außerdem kein konfiguriertes `deploy-command` oder `rollback-command` und bricht ohne Deploy-Befehl absichtlich ab. Ein echter Deploy-/Rollback-Lauf sowie Environment-/Secret-Konfiguration bleiben offen. Das lokale Compose-Staging ist kein Produktionsnachweis.

**Historischer Stand 13.11.2026:**
- T1: `deploy/environments/{dev,staging,production}.yaml` (nur Namen, Platzhalter-Adressen, nur `production` mit Gate-3-Pflicht).
- T2: `.github/workflows/deploy.yml` (workflow_call): Gate 3, Build, cosign-Schritt, Smoke-Test, Deploy-Schritt als Platzhalter (ohne `deploy-command` bricht er vor dem Deploy ab), Health-Check, Rollback. Gate-3-Route `GET <SPECLAB_RELEASE_API>/releases/<version>/gates/3` mit `status == "approved"` ist angenommen, nicht mit SpecLab abgestimmt. Gate nur für `production`: Entscheidung offen.
- T7: `docs/rollback-probe.md` als Vorlage.
- Offen laut damaligem Stand: T3 (SpecLab-API), T5 (Golden Path ohne Simulation), T6 (Feature-Flags), T8 (DORA). Spätere Implementierungen sind oben eingeordnet; Laufzeitabnahme bleibt separat offen.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Umgebungen `dev`, `staging`, `production` je Dienst beschreiben (Konfiguration ohne Geheimnisse) | je Dienst `deploy/` | Review | A-1 |
| T2 | Wiederverwendbarer Workflow `deploy.yml`: Build, cosign-Signatur, Smoke-Test, Deploy-Schritt (gekapselt), Health-Check, Auto-Rollback | `sdlc-plattform/.github/workflows/deploy.yml` | Workflow-Test gegen lokale `staging` | A-2, AK-3 |
| T3 | SpecLab-API für Release-Status (Gate 3) und Abfrage im Deploy-Job | SpecLab `release/`, `deploy.yml` | Integrationstest; AK-1 | A-3, AK-1 |
| T4 | `release.deployed` und `release.rolled_back` senden (mit Image-Digest) | `deploy.yml`, `sdlc-contracts/fixtures/events/` | Ereignis in company-mcp; AK-2 | A-4, AK-2 |
| T5 | Golden Path: Simulation durch Deploy gegen lokale `staging` ersetzen | `sdlc-plattform/golden-path/steps/protocol.py`, `run.py` | Lauf ohne `simulated`; AK-4 | A-4, AK-4 |
| T6 | Konfigurationsbasierte Feature-Flags mit Besitzer und Ablaufdatum, Übernahme in den Nachweis | ein Pilotdienst, company-mcp `evidence/` | Test | A-5 |
| T7 | Rollback-Probe in `staging` mit Protokoll | `sdlc-plattform/docs/rollback-probe.md` | Protokoll | A-6 |
| T8 | DORA-Kennzahlen aus Ereignissen (Erweiterung WS-07) | company-mcp | Test mit Fixture-Ereignissen | A-7 |
