# Produktkarte SDLC

Stand: 16.11.2026 · Grundlage: ADR-001…004 (ADR-003 revidiert) · Spec WS-08 A-2 · Gesamtbild: [PROJEKTUEBERSICHT.md](PROJEKTUEBERSICHT.md)

Pro Nutzeraufgabe ein führendes Produkt. Andere Systeme sind Zulieferer oder Sidecar.

| Nutzeraufgabe | Führendes Produkt | Zielgruppe | Nutzen in einem Satz | Schnittstellen |
|---|---|---|---|---|
| Anforderung freigeben und übergeben | SpecLab | PO, BA, Spec-Autoren | Freigegebene Specs verlassen SpecLab als `factory-spec/v1` mit Prüfsumme. | Export an ACTOR, Pontix-Validator, ai-learning-Ingest |
| Arbeitspakete umsetzen (ohne Jira-Zwang) | ACTOR | Teams ohne Jira-Zwang | Spec wird zu Aufgaben, Agenten und Review-Feedback mit Empfangsbestätigung. | Import `factory-spec/v1`, Handoff vom Prüfstand, `company-brain`/MCP-Kontext |
| Arbeit in Jira begleiten | Pontix | Teams in Jira | Jira-Sidecar mit denselben Verträgen und demselben Prüfstand-Review. | factory-spec-Validator, Jira, Prüfstand |
| Änderung gegen Spec prüfen | Prüfstand (Pipeline) | Reviewer, CI | Diffs und MRs werden gegen Spec und Regeln geprüft, ohne Geheimnisse zu loggen. | CLI, Handoff an ACTOR, `company-brain` Kontext-Bundle |
| Skills freigeben und versionieren | KANON | Kuratoren, Plattform | Nur freigegebene Skills mit Lizenz und Herkunft werden Wahrheit. | Sync an company-mcp, Eval-Attestierung |
| Skills und Modelle ausliefern, Kosten führen | company-mcp | Plattform, Dienste | Ein Katalog und später ein Gateway; Ledger für Läufe und Kosten. | MCP, Katalog-Sync, künftig `/llm/v1` |
| Regelvorschläge einreichen | company-skill-path | Reviewer, Security | Wiederkehrende Befunde werden Vorschläge für KANON, keine zweite Skill-Wahrheit. | Regelvorschläge, KANON-Übergabe |
| Wissen aus Code & Fachdoku lesen, Drift prüfen & chatten | company-brain (Open Brain) | Entwickler, Fachbereich, Go-live, Agenten | Einheitliche Wissens-Plattform: Code-Wiki (`/api/ref`, `context`, `/api/local/pages`, `wiki.updated`), Drift-/Go-live-Prüfung, Chat mit Context-Ring, Zirkeln, Uploads & Agenten. | Wiki-API (lesend & dienst-authentifiziert schreibend), `wiki.updated`, MCP-Client; offen: `docgen`, `/mcp`-Server, Eval-Export nach WS-17-Freigabe |
| Entwickler onboarding aus Specs | ai-learning | Entwickler, L&D | Freigegebene Specs werden Lerninhalt; kein Ersatz für SpecLab. | factory-spec-Ingest |
| Nachweis pro Release | company-mcp (WS-06) | Auditor, Release-Manager | Ein Dokument von Spec bis Freigabe, Modell und Kosten. | Ereignisse `sdlc-event/v1`, Evidence-API |
| Design und Risiken festhalten (geplant, WS-20) | SpecLab | DEV-Lead, Architektur, Security | Entscheidungen und Bedrohungsmodell stehen an der Spec und im Nachweis. | `## Design` in `factory-spec/v1`, ADR-Register |
| Tests ausführen und belegen (geplant, WS-21) | CI der Repos, Golden-Path-Umgebung | Entwicklung, QA | Vier Teststufen in reproduzierbaren Umgebungen, Ergebnis als Ereignis. | `test.completed`, WS-09-Kriterienbelege |
| Ausliefern (geplant, WS-22) | Deploy-Workflow in `sdlc-plattform`, Freigabe in SpecLab | Release-Manager, Betrieb | Deploy nur mit Gate 3, mit Rollback und echtem `release.deployed`. | Gate-3-API, `release.deployed`, `release.rolled_back` |
| Betreiben und alarmieren (geplant, WS-23) | Observability-Stack in `sdlc-plattform` | Betrieb, Bereitschaft | Service-Ziele, Burn-Rate-Alarme und Runbooks pro Dienst. | `slo.yaml`, Alertmanager → company-mcp |

## Was bewusst nicht führend ist

- Flightdeck ist nicht im Workspace und steuert keinen Golden Path.
- Alt-Wiki (Hub & CLI) und `contextchat` sind durch die Vollintegration in `company-brain` abgelöst und zur schreibgeschützten GitHub-Archivierung vorgesehen (ADR-003, 16.11.2026).
- ACTOR `review-pr` und Pontix-eigene Review-Prompts weichen dem Prüfstand (ADR-002).
- Drei Skill-Schreibstellen bleiben nur bis zur Migration nach ADR-001.
