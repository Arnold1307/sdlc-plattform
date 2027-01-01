# SDLC-Plattform: Specs und Aufgaben

**Lokale Testdaten:** Dieses Repo ist ein Spezifikations- und Workflow-Repository
ohne interaktive Produktanmeldung. Es gibt keine Testkonten oder Login-Seite;
lokale Pruefungen laufen ueber die vorhandenen Skripte und CI-Fixtures.
[Details](docs/local-demo.md).

![SDLC-Kette und Plattformaufgaben](docs/overview.svg)

**Einstieg:** [Einführung](INTRODUCTION.md) · [Architekturbild](docs/overview.svg) · [aktueller Projektstatus](PROJEKTSTATUS.md) · [SDLC-Kette](docs/sdlc-kette.md) · [Eigenständige Anwendungsprofile](docs/runtime-profile-matrix.md) · [UI-Design-Prüfung](docs/ui-design-audit.md)

> Die folgende Arbeitsbereichstabelle ist ein historischer Arbeitsstand. Für neuere lokale Befunde und offene Abnahmen gilt der datierte [Projektstatus](PROJEKTSTATUS.md); Zielbilder sind keine Zusage eines produktiven Betriebs.

Stand: 31.12.2026 (Tabelle der Arbeitsbereiche ist historischer Einstiegsstand; aktueller Status in [PROJEKTSTATUS.md](PROJEKTSTATUS.md)). Dieser Ordner enthält die Specs (was und warum) und Aufgabenlisten (wie, in welcher Reihenfolge) für alle Arbeitsbereiche aus der Portfolio-Analyse. Er ersetzt keine Projekt-Doku, sondern beschreibt die Arbeit **über** die Repos hinweg.

## Die Projekte auf einen Blick

Die Projekte bilden zusammen den Weg von der Idee bis zur Wirkung im Betrieb. Jedes lässt sich einzeln nutzen.

| Phase | Projekt | Was es tut | Form |
|---|---|---|---|
| 0 Idee | [Lodestar](https://github.com/Arnold1307/Lodestar) | Sammelt Ideen und Beschwerden, bündelt Doppeltes, bewertet mit RICE und begründet jede Zu- oder Absage | API, keine Oberfläche |
| 1 Anforderung | [SpecLab](https://github.com/Arnold1307/SpecLab) | Macht aus einem Wunsch mit KI-Rückfragen eine geprüfte, freigegebene Spezifikation | Web-Anwendung |
| 2 Architektur | [Keystone](https://github.com/Arnold1307/Keystone) | Hält Entscheidungen und Risiken neben dem Code; akzeptierte Risiken laufen ab | Kommandozeile, Action |
| 3 Umsetzung | [ACTOR](https://github.com/Arnold1307/ACTOR) | Kanban-Board, in dem KI-Agenten Aufgaben bis zum Pull Request bearbeiten | Desktop-App |
| 4 Review | [Prüfstand](https://github.com/Arnold1307/Pruefstand) | Prüft Änderungen vor dem Merge auf Geheimnisse und fehlende Tests zu Kriterien | Kommandozeile, Action |
| 5 Build | [Foundry](https://github.com/Arnold1307/Foundry) | Derselbe Build lokal und in der CI; findet unsichere Workflows und pinnt Actions | Kommandozeile, Action |
| 6 Test | [Crucible](https://github.com/Arnold1307/Crucible) | Zeigt, welche Akzeptanzkriterien ein stabiler Test wirklich belegt | Kommandozeile, Action |
| 7 Sicherheit | [Aegis](https://github.com/Arnold1307/Aegis) | Fasst Scanner-Berichte zu einem Urteil zusammen; Ausnahmen laufen ab | Kommandozeile, Action |
| 8 Auslieferung | [Slipway](https://github.com/Arnold1307/Slipway) | Liefert nur aus, was belegt ist, und rollt bei Fehlern zurück | Kommandozeile, Action |
| 9 Nachweis | [ReleaseProof](https://github.com/Arnold1307/ReleaseProof) | Beantwortet je Release: welche Anforderung, wer hat freigegeben, welche KI | Kommandozeile, Action |
| 10 Betrieb | [Sentinel](https://github.com/Arnold1307/Sentinel) | Macht aus Service-Zielen Alarmregeln und prüft die Bereitschaft | Kommandozeile, Action |
| 11 Incident | [Phoenix](https://github.com/Arnold1307/Phoenix) | Führt Incidents als Dateien; schließen geht erst mit Ursache und Maßnahme | Kommandozeile, Action |
| 12 Wirkung | [Tidemark](https://github.com/Arnold1307/Tidemark) | DORA- und KI-Kennzahlen mit ausgewiesener Unsicherheit, nie je Person | Kommandozeile, Action |
| Querschnitt | [Portcullis](https://github.com/Arnold1307/Portcullis) | Findet Standardpasswörter und überfällige Rotationen, zeigt nie einen Wert | Kommandozeile, Action |
| Querschnitt | [company-mcp](https://github.com/Arnold1307/company-mcp) | Zentrale Stelle für Skills, Prompts, KI-Gateway und Ereignisse | Web-Anwendung, MCP-Server |
| Querschnitt | [company-brain](https://github.com/Arnold1307/company-brain) | Findet Widersprüche zwischen Fachdoku und Code, immer mit Zitat | Web-Anwendung |
| Querschnitt | ai-learning | Macht aus Dokumenten Lerneinheiten mit Video, Text und Quiz | Web-Anwendung, privat |
| Grundlage | [sdlc-contracts](https://github.com/Arnold1307/sdlc-contracts) | Gemeinsame Formate für Specs, Ereignisse und Nachweise | Schemas, Java, Python |
| Querschnitt | [Rulewright](https://github.com/Arnold1307/Rulewright) | Prüft neuen und bestehenden Spring-Code gegen Verträge am Interface und nennt bei Verstößen ein Gegenbeispiel | Maven-Bibliothek |
| Grundlage | [sdlc-plattform](https://github.com/Arnold1307/sdlc-plattform) | Dieses Repo: Specs, Entscheidungen, Gesamtlauf und Übersicht | Dokumentation, Skripte |

### Der Gesamtlauf in einem Bild

![Kettenlauf in 14 Schritten von der Freigabe bis zur Kennzahl](docs/screenshots/kettenlauf.png)

`python chain-demo/run.py` führt eine erfundene Änderung durch neun Werkzeuge. Die Prüfungen und Ereignisse sind echt, ausgerollt wird nichts. [Details](chain-demo/README.md)

### Die Übersichtsseite

![Startseite der Projektübersicht mit dem Weg in fünf Schritten](docs/screenshots/website.png)

Die [Website](site/README.md) erklärt den Hauptweg für Leserinnen und Leser ohne Vorwissen.

## Zielbild

> **Jede KI-Änderung im Code lässt sich bis zur freigegebenen Anforderung zurückverfolgen – mit Beleg, Modell, Kosten und dem Menschen, der freigegeben hat.**

Der USP ist Nachweisbarkeit statt Tempo. Sichtbares Ergebnis ist der **Nachweis pro Release** (WS-06).

## Arbeitsbereiche

| Nr. | Arbeitsbereich | Spec | Aufgaben | Phase / Status | Hängt ab von |
|---|---|---|---|---|---|
| 01 | Gemeinsames Vertragspaket (`sdlc-contracts`) | [Spec](specs/01-vertragspaket.md) | [Plan](tasks/01-vertragspaket.md) | **1 (Abgeschlossen, v1.0.0)** | – |
| 02 | Trace-ID und Observability | [Spec](specs/02-trace-und-observability.md) | [Aufgaben](tasks/02-trace-und-observability.md) | 1 (T1–T3, T6–T8 erledigt; T9 teilweise; T4/T5 warten laut WS-18) | 01 |
| 03 | KI-Gateway in company-mcp | [Spec](specs/03-ki-gateway.md) | [Aufgaben](tasks/03-ki-gateway.md) | 1 | 02 |
| 04 | Einheitliche Anmeldung (Entra ID) | [Spec](specs/04-einheitliche-anmeldung.md) | [Aufgaben](tasks/04-einheitliche-anmeldung.md) | 1 | – |
| 05 | Golden Path Ende-zu-Ende | [Spec](specs/05-golden-path.md) | [Aufgaben](tasks/05-golden-path.md) | 2 (lokaler Ablauf/Trace dokumentiert; GitHub-CI und Loki-Nachweis offen; Release im Standardmodus simuliert) | 01, 02 (03, 04 optional) |
| 06 | Nachweis pro Release (USP) | [Spec](specs/06-nachweis-pro-release.md) | [Aufgaben](tasks/06-nachweis-pro-release.md) | 2 | 01, 02, 03, 05 |
| 07 | Wirkungsmessung | [Spec](specs/07-wirkungsmessung.md) | [Aufgaben](tasks/07-wirkungsmessung.md) | 2 | 02, 05 |
| 08 | Portfolio-Bereinigung und Produktgrenzen | [Spec](specs/08-portfolio-bereinigung.md) | [Aufgaben](tasks/08-portfolio-bereinigung.md) | 1 (ADRs T1–T4 erledigt), 3 (Umsetzung offen) | – |
| 09 | Spec-Abdeckung im Prüfstand | [Spec](specs/09-spec-abdeckung.md) | [Aufgaben](tasks/09-spec-abdeckung.md) | 2 | 01 |
| 10 | Rückkanal aus dem Betrieb | [Spec](specs/10-betriebsrueckkanal.md) | [Aufgaben](tasks/10-betriebsrueckkanal.md) | 3 | 01, 08 |
| 11 | Regression für Modelle und Skills | [Spec](specs/11-regression-modelle-skills.md) | [Aufgaben](tasks/11-regression-modelle-skills.md) | 3 | 03, 08 |
| 12 | Betriebsreife (Release, Rollback, Scans, CI) | [Spec](specs/12-betriebsreife.md) | [Aufgaben](tasks/12-betriebsreife.md) | 1 (sofort) | – |
| 13 | Frontend-Vereinheitlichung | [Spec](specs/13-frontend.md) | [Aufgaben](tasks/13-frontend.md) | 3 | 08 |
| 14 | Prüfstand-Replay bekannter Fehler | [Spec](specs/14-mr-replay.md) | [Aufgaben](tasks/14-mr-replay.md) | 2 (Entwurf) | – |
| 15 | Ticket-Plan im Vertrag | [Spec](specs/15-ticketplan.md) | [Aufgaben](tasks/15-ticketplan.md) | 1 (Entwurf, vor 05) | 01 |
| 16 | Herkunft importierter Skills | [Spec](specs/16-skill-herkunft.md) | [Aufgaben](tasks/16-skill-herkunft.md) | 1 (Entwurf, vor 08-Umsetzung) | – |
| 17 | Freigabe der Eval-Exporte | [Spec](specs/17-eval-datenschutz.md) | [Aufgaben](tasks/17-eval-datenschutz.md) | 1 (Entscheidung), 3 (Nutzung) | blockiert 11 für Realdaten |
| 18 | Schnitt und Reihenfolge | [Spec](specs/18-schnitt-und-reihenfolge.md) | [Aufgaben](tasks/18-schnitt-und-reihenfolge.md) | **Angenommen** 10.11.2026 | steuert Reihenfolge |
| 19 | Abnahmefähigkeit und Bedienqualität | [Spec](specs/19-abnahme-und-bedienqualitaet.md) | [Aufgaben](tasks/19-abnahme-und-bedienqualitaet.md) | Entwurf 12.11.2026 | konkretisiert Abnahme von 02/03/05/06/12/13 |
| 20 | Architektur- und Design-Stufe | [Spec](specs/20-architektur-und-design.md) | [Aufgaben](tasks/20-architektur-und-design.md) | T1, T2, T6 umgesetzt, T8 teilweise; Rest überführt in **Keystone** (ADR-005) | 01, 05, 06 |
| 21 | Testausführung, Testumgebungen, Testdaten | [Spec](specs/21-testausfuehrung.md) | [Aufgaben](tasks/21-testausfuehrung.md) | Entwurf 13.11.2026; T1, T5, T8 lokal, T2 teilweise; überführt in **Crucible** (ADR-005) | 05, 06, 09, 12 |
| 22 | Auslieferung und Umgebungen | [Spec](specs/22-auslieferung-und-umgebungen.md) | [Aufgaben](tasks/22-auslieferung-und-umgebungen.md) | Teilweise: Umgebungsdateien, Deploy-Workflow, Ereignissender und Rollback-Vorlage vorhanden; `staging` ist lokaler Compose-Stack; echter Deploy/Rollback fehlt; überführt in **Slipway** (ADR-005) | 06, 12, 21 |
| 23 | Betrieb: Service-Ziele, Alarmierung, Bereitschaft | [Spec](specs/23-betrieb-slo-und-alarmierung.md) | [Aufgaben](tasks/23-betrieb-slo-und-alarmierung.md) | Teilweise lokal: SLO-Regeln, Dashboards, Prober und Webhook vorhanden; Scrape/Zustellung offen; Prüfstand- und Budget-Exporter fehlen; überführt in **Sentinel** (ADR-005) | 02, 10, 22 |
| 24 | Ereignis-Feed in company-mcp | [Spec](specs/24-ereignis-feed.md) | [Aufgaben](tasks/24-ereignis-feed.md) | Entwurf 12.12.2026; Voraussetzung der Phasenprojekte | 06, 04 |
| 25 | Anschluss der Bestandsprojekte (Outbox, richtige Freigebende, Senderprüfung, Vertrag 2.2.0) | [Spec](specs/25-anschluss-bestandsprojekte.md) | [Aufgaben](tasks/25-anschluss-bestandsprojekte.md) | Entwurf 12.12.2026; Teil A vor den Phasenprojekten | 01, 06, 24 |

**Harness Hub:** Der versionierte Katalog liegt unter [harnesses/](harnesses/README.md). ACTOR vergleicht dokumentierte Fähigkeiten, zeigt die GitHub-Actions-Historie lesend an und schlägt Profiländerungen als Pull Request vor; Runner-Code bleibt in den jeweiligen Projekten.

**Übersichten zu Skripten und Workflows:** [scripts/README.md](scripts/README.md) (Skripte, Aufruf, Tests) · [.github/workflows/README.md](.github/workflows/README.md) (Workflows und Gates) · [observability/README.md](observability/README.md) (Stack, Alerting, Prober) · [deploy/vps/README.md](deploy/vps/README.md) (VPS-Go-Live mit Caddy-Auto-TLS & Backups) · [docs/repo-schutz.md](docs/repo-schutz.md) (Schutz von `main` und Geheimnissen).

**Übersichtsseite:** [site/README.md](site/README.md): statische Website, die zehn Kernprojekte und neun Werkzeuge erklärt (früher eigenes Repo `sdlc-overview`, seit 12.12.2026 hier). Bauen mit `python site/build.py`.

**Aktueller Umsetzungs- und Nachweisstand:** [PROJEKTSTATUS.md](PROJEKTSTATUS.md) ist die führende Statusübersicht; [Status-Governance](docs/status-governance.md) definiert die Belegregeln. Der [Integrationsplan](docs/superpowers/plans/2026-11-14-sdlc-naechste-schritte.md) hält die nächsten überprüfbaren Schritte fest. Tabellen mit älteren Stichtagen in der Portfolio-Übersicht sind historische Snapshots, keine aktuellen Abnahmen.

**Projektübersicht, Stand 12.12.2026:** [PROJEKTUEBERSICHT.md](PROJEKTUEBERSICHT.md) – alle Projekte, Zusammenhänge, SDLC-Abdeckung, Lücken und Verbesserungen.

**Aktueller Plan:** [VERBESSERUNGSPLAN-2026-12.md](VERBESSERUNGSPLAN-2026-12.md). **Alle Werkzeuge in einem Lauf:** [chain-demo](chain-demo/README.md).

**Durchgehende Kette und Phasenprojekte (ADR-005, seit 22.12.2026 als schlanke Werkzeuge umgesetzt):** [docs/sdlc-kette.md](docs/sdlc-kette.md) beschreibt Kennungen, Gates, Ereignisse, Zustellregel und Vertragsänderungen. Für die fehlenden SDLC-Phasen gibt es zehn eigene Projekte mit README und Specs, je ein Ordner neben diesem Repo: Lodestar (Idee), Keystone (Architektur), Foundry (Build/CI), Crucible (Test), Aegis (Sicherheit), Slipway (Auslieferung), Sentinel (Betrieb), Phoenix (Incident), Tidemark (Wirkung), Portcullis (Identität). WS-04, 07, 10, 12 und 20–23 sind dorthin überführt.

**Historische Prüfung, 12.11.2026:** [Produkt-, Technik- und UX-Bericht](docs/reviews/2026-11-12-produkt-technologie-ux.md). Damalige Befunde (roter Trace-Nachweis, nicht startender Gateway-Testkontext, responsives Layout) sind eine Momentaufnahme vom 12.11.2026; der aktuelle Verifikationsstand steht in [PROJEKTSTATUS.md](PROJEKTSTATUS.md). [Prüfergebnisse](docs/reviews/2026-11-12-pruefergebnisse.txt) und WS-19 dokumentieren den historischen Umfang.

## Reihenfolge

```
Phase 1 (Fundament, 2–4 Wochen)
  12 Betriebsreife: Sofortmaßnahmen ──┐
  08 Entscheidungen (ADR-001…004) ────┤
  01 Vertragspaket (✓ ERLEDIGT) ─────► 02 Trace ─────► 03 KI-Gateway
  04 Anmeldung (parallel)
Phase 2 (Golden Path als Produkt, 4–6 Wochen)
  05 Golden Path ─────► 06 Nachweis pro Release
  09 Spec-Abdeckung (parallel)    07 Wirkungsmessung
Phase 3 (Ausbau)
  08 Umsetzung · 10 Rückkanal · 11 Regression · 13 Frontend
```

[WS-18](specs/18-schnitt-und-reihenfolge.md) ist seit 10.11.2026 angenommen. Vor dem Golden Path laufen die ADRs aus WS-08, die Trace-Aufgaben T6–T9, der Offline-Replay (WS-14) und der Ticket-Plan (WS-15).

## Entscheidungen

| Nr. | Entscheidung | Status / Beschluss | Blockiert |
|---|---|---|---|
| E1 | Quelle der Wahrheit für Skills | **Revidiert (ADR-001):** company-mcp ist die einzige Skill-Plattform; KANON und company-skill-path sind darin aufgegangen und archiviert | 08, 10, 11 |
| E2 | Umsetzungssystem: ACTOR oder Pontix | **ACTOR ist das einzige Umsetzungssystem**; Pontix und `pons` sind entfernt (ADR-002, revidiert 12.12.2026) | 05, 08 |
| E3 | Rolle von contextchat, company-brain, Alt-Wiki | **Revidiert 16.11.2026 (ADR-003):** `company-brain` (Open Brain) vereint Code-Wiki, `docgen`, Abweichungsprüfung, Chat/Context-Ring/Uploads/Agenten und `/mcp`; Alt-Wiki und `contextchat` werden auf GitHub archiviert | 08 |
| E4 | Ort des Nachweis-Moduls | company-mcp (hat Run-Ledger und Kosten) | 06 |
| E5 | Identitätsanbieter | Entra ID für alle Dienste; lokales Login nur im Profil `dev` | 04 |
| E6 | Verteilung der Bibliotheken | **Beschlossen & Umgesetzt:** Git-Repository `Arnold1307/sdlc-contracts` mit Release-Tag `v1.0.0`; Maven & Python-Parser lokal & CI-fähig | – |
| E7 | Dieser Ordner als Git-Repo | **Beschlossen & Umgesetzt:** Eigenes Repository `Arnold1307/sdlc-plattform` auf GitHub | – |

## Wie die Dokumente gelesen werden

- **Specs** beschreiben Problem, Ziel, Anforderungen (`A-n`), Akzeptanzkriterien (`AK-n`, Gegeben/Wenn/Dann), Nicht-Ziele und Risiken.
- **Aufgaben** sind so geschnitten, dass jede eine eigene Prüfung und einen eigenen Commit hat. WS-01 ist als ausführbarer TDD-Plan ausgearbeitet, weil es als Erstes läuft und alle anderen davon abhängen. Für die übrigen Arbeitsbereiche gilt: **Vor dem Start wird die Aufgabenliste mit dem Skill `superpowers:writing-plans` zu einem TDD-Plan verfeinert**, weil Dateipfade und Signaturen erst nach den vorherigen Arbeitsbereichen feststehen.
- Befunde aus dem Code, auf denen die Specs aufbauen, stehen im Abschnitt „Ausgangslage“ jeder Spec.

## Mitwirken und Sicherheit

- **`main` ist geschützt.** Nur der Inhaber `Arnold1307` kann dort pushen oder Pull Requests mergen. Force-Push und Löschen von `main` sind für alle gesperrt.
- **Änderungen von anderen** laufen über einen eigenen Branch oder Fork und einen Pull Request. Zuständig für das Review ist laut [CODEOWNERS](.github/CODEOWNERS) der Inhaber.
- **Keine Geheimnisse ins Repo.** `.env`-Dateien und private Schlüssel sind per `.gitignore` ausgeschlossen; Secret Scanning mit Push Protection ist eingeschaltet.
- **Sicherheitslücken** bitte vertraulich melden: [SECURITY.md](SECURITY.md).

## Engineering-Leitfaden und Agenten

- [Engineering- und Spezifikationsleitfaden](docs/engineering-guide.md)
- [Entwicklungsablauf, Skills und Agenten](docs/agent-development.md)
- [Agent-Anweisungen](AGENTS.md)
- [Skills](.agents/skills/) und [Agents](.agents/agents/)
