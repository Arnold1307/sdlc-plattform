# Produktkarte SDLC

Stand: 16.11.2026 · Grundlage: ADR-001…004 (ADR-003 revidiert) · Spec WS-08 A-2 · Gesamtbild: [PROJEKTUEBERSICHT.md](PROJEKTUEBERSICHT.md)

Pro Nutzeraufgabe ein führendes Produkt. Andere Systeme sind Zulieferer oder Sidecar.

| Nutzeraufgabe | Führendes Produkt | Zielgruppe | Nutzen in einem Satz | Schnittstellen |
|---|---|---|---|---|
| Anforderung freigeben und übergeben | SpecLab | PO, BA, Spec-Autoren | Freigegebene Specs verlassen SpecLab als `factory-spec/v1` mit Prüfsumme. | Export an ACTOR und Prüfstand, ai-learning-Ingest |
| Arbeit planen und umsetzen | ACTOR | Entwicklungs- und Plattformteams | Spec wird zu Aufgaben, Agenten und Review-Feedback mit Empfangsbestätigung. | Import `factory-spec/v1`, Handoff vom Prüfstand, `company-brain`/MCP-Kontext |
| Änderung gegen Spec prüfen | Prüfstand (Pipeline) | Reviewer, CI | Diffs und MRs werden gegen Spec und Regeln geprüft, ohne Geheimnisse zu loggen. | CLI, Handoff an ACTOR, `company-brain` Kontext-Bundle |
| Skills freigeben, versionieren und ausliefern; Regelvorschläge | company-mcp | Kuratoren, Plattform, Reviewer | Ein Katalog mit Freigabe, Lizenz und Herkunft; Regelvorschläge aus Prüfstand und Incidents werden dort freigegeben. | MCP (`skill_search`, `load_skill`), Vorschläge, Eval Lab |
| KI-Aufrufe leiten, Kosten führen | company-mcp | Plattform, Dienste | Ein Gateway mit Ledger, Euro-Budget und Fallback für alle Dienste. | `/llm/v1`, Ereignisse `sdlc-event/v1` |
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
- Pontix (Jira-Sidecar) und sein Duplikat `pons` sind aus dem Portfolio entfernt (ADR-002, revidiert 12.12.2026). ACTOR `review-pr` weicht dem Prüfstand.
- KANON und company-skill-path sind in company-mcp aufgegangen und auf GitHub archiviert (ADR-001, revidiert).
- Die Übersichtsseite (früher eigenes Repo `sdlc-overview`) liegt jetzt unter `sdlc-plattform/site/`.
