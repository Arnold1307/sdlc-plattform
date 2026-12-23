# GitHub-Workflows in sdlc-plattform

Drei Workflows sind wiederverwendbar (`on: workflow_call`). Die Repos rufen sie mit
`uses: <owner>/sdlc-plattform/.github/workflows/<datei>@<Tag oder SHA>` auf und übergeben ihre Befehle als Eingaben.
Der vierte Workflow (`golden-path.yml`) läuft in diesem Repo selbst.

Prüfung der Dateien: `python scripts/check-workflows.py` (Details in `scripts/README.md`).

| Datei | Art | Jobs | Gates und Schwellen | Ereignisse |
|---|---|---|---|---|
| `test-stages.yml` | wiederverwendbar | `unit`, `service`, `contract`, `e2e` | Jede Stufe ist ein eigener Job mit eigenem Status. `e2e` läuft nur, wenn der Aufrufer `run-e2e` nicht auf `false` setzt. Ein roter `contract`-Job blockiert den Merge erst, wenn er als Pflicht-Status in der Branch-Protection steht (Repo-Einstellung). | `test.completed` nach jeder Stufe, auch nach einer roten Stufe (`if: always()`). Quelle sind die Zähler in `test-results/<stufe>.json`. |
| `security.yml` | wiederverwendbar | `gitleaks`, `trivy`, `semgrep`, `bandit`, `osv-scanner`, `sbom` | `trivy`: bricht bei Schweregrad aus `trivy-severity` (Standard `CRITICAL`) mit vorhandenem Fix ab. `semgrep`: bricht bei Befund der Schwere `ERROR` ab. `bandit`: bricht bei hoher Schwere (`-lll`) ab. `osv-scanner`: bricht bei jedem Befund ab. `gitleaks`: Befund bricht ab (Standard der Action). `sbom` erzeugt nur das Artefakt `sbom-cyclonedx`. | keine |
| `deploy.yml` | wiederverwendbar | `deploy`: Umgebung prüfen, Gate 3, Build, cosign-Signatur, Smoke-Test, Server-Wartung, Deploy, Health-Check, Rollback | **Gate 3:** `prod` braucht die Freigabe `approved` aus SpecLab (`GET <SPECLAB_RELEASE_API>/releases/<version>/gates/3`). `dev` und `staging` brauchen sie nicht. **Platzhalter:** Ohne `deploy-command` bricht der Workflow vor dem Deploy ab. **Server-Wartung:** Läuft nur mit `deploy-command`, vor dem Deploy. Entfernt auf dem Zielserver alte Images des Dienstes außer `version` und `previous-version` und führt `apt-get update` und `upgrade` aus. Verbindung per SSH mit den Variablen `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_KNOWN_HOSTS` und dem Secret `DEPLOY_SSH_KEY` (je Environment). Fehlt etwas, bricht der Schritt ab. **Rollback:** nur, wenn der Deploy-Schritt gestartet wurde und danach etwas fehlschlug. | `release.deployed` nach grünem Health-Check, `release.rolled_back` nach erfolgreichem Rollback. Nur, wenn `COMPANY_MCP_EVENTS_URL` gesetzt ist. |
| `golden-path.yml` | Workflow dieses Repos | `ohne-actor`, `run` | Montags 02:00 UTC, manuell (`workflow_dispatch`) und bei Änderungen an `golden-path/**`. Timeout 15 Minuten. Ein roter Schritt macht den Lauf rot. | keine. Traces gehen an den OTLP-Collector im Compose-Stack. |

## Offen

- Zielplattform für den Deploy-Schritt fehlt (WS-22). Ohne sie deployt `deploy.yml` nichts.
- Server-Wartung (`deploy.yml`) ist gegen keinen echten Server gelaufen. Die Variablen und das Secret müssen je Environment gesetzt werden, sobald der Zielserver steht.
- SpecLab-API für Gate 3 ist als Annahme beschrieben und nicht vereinbart (WS-22 T3).
- Umgebungsschutz in GitHub (Environment Protection) ist Repo-Einstellung und nicht im Workflow.
- SHA-Pinning der Actions ist offen. Die Vorlagen nutzen Versions-Tags, bis die SHAs geprüft sind (siehe Kopf von `security.yml`).
- Ob die Jobs als Pflicht-Status in der Branch-Protection stehen, lässt sich aus dem Repo nicht prüfen.
- `test.completed` und `release.*` brauchen `COMPANY_MCP_EVENTS_URL`, `COMPANY_MCP_TENANT_ID` und `COMPANY_MCP_SERVICE_TOKEN` in den aufrufenden Repos.
- `golden-path.yml` hat zwei Jobs. „Teillauf ohne ACTOR“ (Schritte 6–8) braucht kein Secret. Der „Gesamtlauf“ (Schritte 1–8) braucht das Repo-Secret `GH_MULTI_REPO_TOKEN`: ein feingranulares Read-Only-PAT nur auf `ACTOR`, weil die übrigen Repos öffentlich sind. Fehlt es, wird der Gesamtlauf übersprungen und eine Warnung ausgegeben. Ein grüner Workflow ohne Gesamtlauf belegt also nicht die ganze Kette.
