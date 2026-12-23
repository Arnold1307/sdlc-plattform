# Verbesserungsplan SDLC-Workspace

> Abgelöst durch [VERBESSERUNGSPLAN-2026-12.md](VERBESSERUNGSPLAN-2026-12.md). Dieser Stand bleibt als Verlauf.

## Aktualisierung 14.11.2026

Die nachfolgenden Abschnitte fassen eine ältere Momentaufnahme zusammen. Für aktuelle Statusangaben gilt [PROJEKTSTATUS.md](PROJEKTSTATUS.md), für Reihenfolge und Beleggrenzen der [Plan SDLC Integrationsreife nächste Schritte](docs/superpowers/plans/2026-11-14-sdlc-naechste-schritte.md). Stand 14.11.: SpecLab-Outbox/HTTP-Empfänger ist lokal mit PostgreSQL belegt, echter ACTOR-Receipt fehlt; Alertmanager-Konfiguration ist syntaktisch geprüft, Secret-Mount/Zustellung fehlen; Alt-Wiki-Metriken sind statisch abgeglichen, laufender Scrape fehlt; lokales Compose-Staging ist ausgewählt, aber ohne Deploy-/Rollback-Aufruf und für GitHub-hosted Runner nicht über `localhost` erreichbar. „Code vorhanden“ ist nicht gleich „Betrieb nachgewiesen“.

Stand: 09.11.2026. Grundlage: Auswertung aller Projekte (Git-Stand, TODO-Dateien, Projektdokumente). Diese Liste ist der Arbeitsplan für die sieben Punkte aus der Gesamtbewertung.

## Die sieben Punkte

| # | Punkt | Projekte | Status | Blocker / Nächster Schritt |
|---|---|---|---|---|
| 1 | Prüfstand an echten MRs anschließen (Replay vergangener MRs mit bekannten Fehlern) | Pipeline | offen | GitLab-Testinstanz, Modell-API-Schlüssel, Anbieterfreigabe (`MVP_DECISION.md`) |
| 2 | Golden-Path-Lauf: Demo-Spec durch SpecLab → ACTOR → Prüfstand → Alt-Wiki | SpecLab, ACTOR, Pipeline, Alt-Wiki | lokal weitgehend belegt (WS-05 T1–T9); CI-Lauf offen | Lokaler Trace-Nachweis 13.11.2026: Tempo liefert speclab, actor, Alt-Wiki-Hub und pruefstand für einen Lauf ([Nachweis](observability/NACHWEIS.md)). Offen: Pipeline-Modul `telemetry.py` committen (sonst scheitert die CI), Loki-Nachweis, realer CI-Lauf, echte menschliche Freigabe, Deployment nur simuliert |
| 3 | company-skill-path rollout-fähig machen | company-skill-path | weitgehend erledigt | Admin-Bootstrap, LoginRateLimiter und AiRateLimitInterceptor umgesetzt und committet. Offen: Euro-Budgetierung vor Live-Rollout |
| 4 | `company-brain` + Alt-Wiki + `contextchat` zu einer Plattform (`company-brain`) konsolidieren | company-brain, Alt-Wiki, contextchat | in Umsetzung (ADR-003 revidiert 16.11.2026) | Vollintegration in `company-brain`; altes „company-brain verkleinern“ verworfen; anschließend GitHub-Archivierung von Alt-Wiki und `contextchat` |
| 5 | Drei Skill-Speicher klären (company-mcp, company-skill-path, KANON) | alle drei | Entscheidung vorbereitet (ADR E1 in WS-08) | KANON führt, company-mcp liefert aus, company-skill-path wird Regel-Workflow auf KANON |
| 6 | Release, Rollback, Incident und Sicherheitsscans ergänzen | SDLC gesamt | vorbereitet (WS-12) | CI-Läufe in den Repos |
| 7 | Projektstatus versionieren (PROJEKTSTATUS.md, Spezifikationen und Pläne) | Workspace | **erledigt** | `sdlc-plattform` und `sdlc-contracts` als Git-Repositories versioniert und auf GitHub (`Arnold1307`) synchronisiert |

## Befunde aus der Prüfung & Umsetzungsstand

- **WS-01 Vertragspaket (`sdlc-contracts`):** Vollständig abgeschlossen. Formatbeschreibung, Schemas, Konformitätsfixtures sowie Java- und Python-Bibliotheken sind erstellt, getestet und in `SpecLab`, `ACTOR`, `ai-learning` und `Pipeline` integriert (Pontix ist seit 12.12.2026 entfernt). Tag `v1.0.0` auf GitHub verankert.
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

## Nachweisstand 13.11.2026

Die älteren Aussagen im Abschnitt „Nächste Schritte“ sind durch die aktuellen Prüfergebnisse zu präzisieren: WS-05 T9 ist nicht abgenommen; der Trace-Lauf scheitert an der Laufzeit-Exportkette. WS-19 P0 T1 ist teilweise umgesetzt (Dublettenprüfungen in SpecLab und ACTOR laufen lokal), aber ohne repräsentative Flyway-Historien ist kein Upgrade-Nachweis erbracht. WS-19 T2 ist nur statisch geprüft (`docker compose config -q`); der Docker-Daemon war nicht erreichbar. T3 bleibt deshalb offen. WS-19 T6 startete mit direktem Maven-Aufruf, Testcontainers brach jedoch vor dem Spring-Kontext wegen fehlendem Docker ab. Der Mapper-Befund ist damit unbestätigt. Die Aufgabennachweise stehen in `PROJEKTSTATUS.md` und `tasks/19-abnahme-und-bedienqualitaet.md`.
