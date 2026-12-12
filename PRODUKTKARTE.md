# Produktkarte SDLC

Stand: 12.12.2026 · Grundlage: ADR-001…005 (ADR-001, ADR-002 und ADR-003 revidiert; ADR-005 Phasenprojekte vorgeschlagen, Kette: [docs/sdlc-kette.md](docs/sdlc-kette.md)) · Spec WS-08 A-2 · Gesamtbild: [PROJEKTUEBERSICHT.md](PROJEKTUEBERSICHT.md)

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
| Ideen und Rückmeldungen annehmen, priorisieren (Entwurf, ADR-005) | **Lodestar** | Portfolioverantwortung, PO, alle Meldenden | Jede Anforderung hat eine angenommene Idee mit Belegen und begründeter Entscheidung. | `idea.accepted` → SpecLab |
| Design und Risiken festhalten (Entwurf, ex WS-20) | **Keystone** | DEV-Lead, Architektur, Security | Design-Dossier, ADRs und Bedrohungsmodell im Produkt-Repo, freigegeben per Review, im Nachweis. | `design.approved`, `sdlc-design/v1`, `register.json` |
| Bauen und Herkunft belegen (Entwurf, ex WS-12) | **Foundry** | Entwicklung, Plattform | Ein Artefakt je Commit mit SBOM und SLSA-Provenance, lokal wie in CI. | `foundry run`, `build.completed` |
| Tests ausführen und belegen (Entwurf, ex WS-21) | **Crucible** | Entwicklung, QA | Vier Teststufen, synthetische Daten, Kriterien-Belege, Flaky-Quarantäne. | `test.completed`, Belege-API |
| Sicherheit und Lieferkette prüfen (Entwurf, ex WS-12) | **Aegis** | Security, Entwicklung | Richtlinie als Code, Ausnahmen per OpenVEX, Überwachung deployter Versionen. | `security.gate_evaluated`, `vulnerability.detected` |
| Ausliefern (Entwurf, ex WS-22) | **Slipway**, fachliche Freigabe in SpecLab | Release-Manager, Betrieb | Umgebungen als Code, Deploy-Richtlinie über alle Gates, Rollback, echtes `release.deployed`. | Gate-Abfragen, `release.*` |
| Betreiben und alarmieren (Entwurf, ex WS-23) | **Sentinel** | Betrieb, Bereitschaft | SLO als Code, Burn-Rate-Alarme, Bereitschaftsplan, Fehlerbudget. | Sloth-SLOs, Router → Phoenix, Fehlerbudget-API |
| Vorfälle führen und daraus lernen (Entwurf, ex WS-10) | **Phoenix**; Rückkanal in company-mcp | Incident Commander, Betrieb | Incident mit Zeitleiste und Deploy-Bezug, Nachbetrachtung, Lehren zurück in die Kette. | `POST /api/v1/incidents/closed` (company-mcp), `postmortem.published` |
| Wirkung messen (Entwurf, ex WS-07) | **Tidemark** | Portfolio, Teams | DORA (5) und SDLC-/KI-Kennzahlen auf Teamebene mit Monatsbericht. | Ereignis-Feed (WS-24), Dashboard „Wirkung“ |
| Anmelden und berechtigen (Entwurf, ex WS-04) | **Portcullis** | alle, Security | Ein Login, eine Identität je Dienst und Pipeline, keine statischen CI-Geheimnisse. | `sdlc-security`, `sdlc_auth`, App-Rollen |

## Was bewusst nicht führend ist

- Flightdeck ist nicht im Workspace und steuert keinen Golden Path.
- Alt-Wiki (Hub & CLI) und `contextchat` sind durch die Vollintegration in `company-brain` abgelöst und zur schreibgeschützten GitHub-Archivierung vorgesehen (ADR-003, 16.11.2026).
- Pontix (Jira-Sidecar) und sein Duplikat `pons` sind aus dem Portfolio entfernt (ADR-002, revidiert 12.12.2026). ACTOR `review-pr` weicht dem Prüfstand.
- KANON und company-skill-path sind in company-mcp aufgegangen und auf GitHub archiviert (ADR-001, revidiert).
- Die Übersichtsseite (früher eigenes Repo `sdlc-overview`) liegt jetzt unter `sdlc-plattform/site/`.
