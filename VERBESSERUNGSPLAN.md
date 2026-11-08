# Verbesserungsplan SDLC-Workspace

Stand: 08.11.2026. Grundlage: Auswertung aller Projekte (Git-Stand, TODO-Dateien, Projektdokumente). Diese Liste ist der Arbeitsplan für die sieben Punkte aus der Gesamtbewertung.

## Die sieben Punkte

| # | Punkt | Projekte | Status | Blocker / Nächster Schritt |
|---|---|---|---|---|
| 1 | Prüfstand an echten MRs anschließen (Replay vergangener MRs mit bekannten Fehlern) | Pipeline | offen | GitLab-Testinstanz, Modell-API-Schlüssel, Anbieterfreigabe (`MVP_DECISION.md`) |
| 2 | Golden-Path-Lauf: Demo-Spec durch SpecLab → ACTOR → Prüfstand → OpenWiki | SpecLab, ACTOR, Pipeline, openwiki | in Vorbereitung (WS-05) | **WS-01 abgeschlossen:** `sdlc-contracts:1.0.0` und `sdlc-receipt/v1` in allen 5 Konsumenten implementiert und getestet. Nächster Schritt: WS-02 (Trace-ID) und WS-05 (Golden Path) |
| 3 | company-skill-path rollout-fähig machen | company-skill-path | weitgehend erledigt | Admin-Bootstrap, LoginRateLimiter und AiRateLimitInterceptor umgesetzt und committet. Offen: Euro-Budgetierung vor Live-Rollout |
| 4 | company-brain verkleinern (Phase 1 zuerst) | company-brain | offen | Freigabe der Spec (Status "Entwurf") |
| 5 | Drei Skill-Speicher klären (company-mcp, company-skill-path, KANON) | alle drei | Entscheidung vorbereitet (ADR E1 in WS-08) | KANON führt, company-mcp liefert aus, company-skill-path wird Regel-Workflow auf KANON |
| 6 | Release, Rollback, Incident und Sicherheitsscans ergänzen | SDLC gesamt | vorbereitet (WS-12) | CI-Läufe in den Repos |
| 7 | Projektstatus versionieren (PROJEKTSTATUS.md, Spezifikationen und Pläne) | Workspace | **erledigt** | `sdlc-plattform` und `sdlc-contracts` als Git-Repositories versioniert und auf GitHub (`Arnold1307`) synchronisiert |

## Befunde aus der Prüfung & Umsetzungsstand

- **WS-01 Vertragspaket (`sdlc-contracts`):** Vollständig abgeschlossen. Formatbeschreibung, Schemas, Konformitätsfixtures sowie Java- und Python-Bibliotheken sind erstellt, getestet und in `SpecLab`, `ACTOR`, `ai-learning`, `Pontix` und `Pipeline` integriert. Tag `v1.0.0` auf GitHub verankert.
- **company-skill-path:** `TODO.md` bereinigt. Der Admin-Bootstrap (`AdminBootstrapRunner`), die Login-Begrenzung (`LoginRateLimiter`) und die KI-Aufrufbegrenzung (`AiRateLimitInterceptor`) sind implementiert und auf `main` gemergt. Offen bleibt nur die euro-basierte Budgetierung.
- **Pipeline:** Schemas aus `sdlc-contracts` migriert, SpecLab-Markdown über Shared Library angebunden, 305 Tests grün.
- **company-brain:** Stand 08.11.2026. 48 Commits auf GitHub synchronisiert.
- **Zentralisierung der Branches:** Alle 13 Repositories im SDLC-Workspace nutzen nun einheitlich den Standard-Branch `main`.

## Vorschlag für die nächsten Schritte

1. **WS-02: Trace-ID und Observability** (W3C Trace-Context über alle Übergaben, strukturierte Logs, Log-Sanitizing).
2. **WS-08: Architekturentscheidungen E1–E5 (ADR-001…005)** formalisieren (Quelle der Wahrheit für Skills, Rolle von contextchat/brain/openwiki).
3. **WS-05: Golden Path Ende-zu-Ende** nach Abschluss von WS-02.
