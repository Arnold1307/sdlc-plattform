# Verbesserungsplan SDLC-Workspace

Stand: 09.11.2026. Grundlage: Auswertung aller Projekte (Git-Stand, TODO-Dateien, Projektdokumente). Diese Liste ist der Arbeitsplan für die sieben Punkte aus der Gesamtbewertung.

## Die sieben Punkte

| # | Punkt | Projekte | Status | Blocker / Nächster Schritt |
|---|---|---|---|---|
| 1 | Prüfstand an echten MRs anschließen (Replay vergangener MRs mit bekannten Fehlern) | Pipeline | offen | GitLab-Testinstanz, Modell-API-Schlüssel, Anbieterfreigabe (`MVP_DECISION.md`) |
| 2 | Golden-Path-Lauf: Demo-Spec durch SpecLab → ACTOR → Prüfstand → OpenWiki | SpecLab, ACTOR, Pipeline, openwiki | in Vorbereitung (WS-05) | **WS-02 T1–T3 erledigt** (Observability-Stack, Java-Muster, SpecLab/ACTOR Tracing). Offen: T4–T9, dann WS-05 Golden Path |
| 3 | company-skill-path rollout-fähig machen | company-skill-path | weitgehend erledigt | Admin-Bootstrap, LoginRateLimiter und AiRateLimitInterceptor umgesetzt und committet. Offen: Euro-Budgetierung vor Live-Rollout |
| 4 | company-brain verkleinern (Phase 1 zuerst) | company-brain | offen | Freigabe der Spec (Status "Entwurf") |
| 5 | Drei Skill-Speicher klären (company-mcp, company-skill-path, KANON) | alle drei | Entscheidung vorbereitet (ADR E1 in WS-08) | KANON führt, company-mcp liefert aus, company-skill-path wird Regel-Workflow auf KANON |
| 6 | Release, Rollback, Incident und Sicherheitsscans ergänzen | SDLC gesamt | vorbereitet (WS-12) | CI-Läufe in den Repos |
| 7 | Projektstatus versionieren (PROJEKTSTATUS.md, Spezifikationen und Pläne) | Workspace | **erledigt** | `sdlc-plattform` und `sdlc-contracts` als Git-Repositories versioniert und auf GitHub (`Arnold1307`) synchronisiert |

## Befunde aus der Prüfung & Umsetzungsstand

- **WS-01 Vertragspaket (`sdlc-contracts`):** Vollständig abgeschlossen. Formatbeschreibung, Schemas, Konformitätsfixtures sowie Java- und Python-Bibliotheken sind erstellt, getestet und in `SpecLab`, `ACTOR`, `ai-learning`, `Pontix` und `Pipeline` integriert. Tag `v1.0.0` auf GitHub verankert.
- **WS-02 Trace und Observability (T1–T3):** Lokaler Stack unter `observability/` (Collector/Tempo/Prometheus/Loki/Grafana); Java-Vorlage `sdlc-contracts/docs/observability-java.md` (Boot 4.1 `starter-opentelemetry`); SpecLab und ACTOR mit TracingConfig und Integrationstests.
- **company-skill-path:** `TODO.md` bereinigt. Der Admin-Bootstrap (`AdminBootstrapRunner`), die Login-Begrenzung (`LoginRateLimiter`) und die KI-Aufrufbegrenzung (`AiRateLimitInterceptor`) sind implementiert und auf `main` gemergt. Offen bleibt nur die euro-basierte Budgetierung.
- **Pipeline:** Schemas aus `sdlc-contracts` migriert, SpecLab-Markdown über Shared Library angebunden, 305 Tests grün.
- **company-brain:** Stand 08.11.2026. 48 Commits auf GitHub synchronisiert.
- **Zentralisierung der Branches:** Alle 13 Repositories im SDLC-Workspace nutzen nun einheitlich den Standard-Branch `main`.

## Nächste Schritte (WS-18 angenommen, 10.11.2026)

1. **WS-05 Golden Path** – T1–T11 erledigt (Unit-Tests `golden-path/tests`, Vitest `local-spec-ref`, ACTOR Flush-Fix, Workflow, Vorführung). Auf `main` gepusht.
2. **WS-03 Gateway (laufend):** TDD-Plan `company-mcp/docs/superpowers/plans/2026-11-10-ws03-ki-gateway.md`. **T1–T7 erledigt** (Alias-Registry, Chat Completions, Ledger/`llm.run`, Euro-Budget, Rate-Limit, Timeout/Fallback mit `fallback_used`, AK-1–AK-3). Nächste Scheibe: T8 embeddings/messages/test-Alias. Dann Consumer-Cutover T11–T14. Euro-Budget nur im Gateway (kein zweites Budget in company-skill-path).
3. **Danach:** WS-06 Nachweis.
3. **Zurueckgestellt laut WS-18:** WS-02 T4/T5, WS-16 vor Skill-Umschaltung, WS-17 vor Real-Eval.

## Specs aus der Prüfung vom 10.11.2026

| Spec | Inhalt | Status |
|---|---|---|
| [WS-14](specs/14-mr-replay.md) | Offline-Replay bekannter Fehler. Live-GitLab bleibt optional. | Umsetzung gestartet |
| [WS-15](specs/15-ticketplan.md) | Ticket-Plan als geprüfter Abschnitt. | Umsetzung gestartet |
| [WS-16](specs/16-skill-herkunft.md) | Herkunftsprüfung vor KANON als einziger Schreibstelle. | wartet auf WS-08-Umsetzung |
| [WS-17](specs/17-eval-datenschutz.md) | Eval-Export gesperrt bis Datenschutzbeschluss. | Entscheidung offen |
| [WS-18](specs/18-schnitt-und-reihenfolge.md) | Engerer Schnitt und Reihenfolge. | **Angenommen** |
