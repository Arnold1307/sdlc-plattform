# Ereignisregister der SDLC-Kette

Stand: 2026-11-18. Ein Eintrag je Ereignistyp (`event_type` im Umschlag `sdlc-event/v1`).
Pfade sind relativ zum Workspace `C:\Develop\SDLC`. Geprüft mit `python scripts/event-registry-check.py` (Tests: `scripts/tests/test_event_registry.py`).

## Status

- **umgesetzt lokal**: Absender-Code im Workspace vorhanden und Fixture im Vertrag `sdlc-contracts` vorhanden.
- **Entwurf**: Vertragsartefakt (Fixture) oder Empfänger-Code vorhanden, aber der Absender fehlt, wird nur simuliert, oder dem Ereignis fehlt die Fixture.
- **geplant**: nur in Specs oder Plänen genannt, im Code nicht gefunden.

Payload-Schemas stehen unter `sdlc-contracts/schemas/payloads/` und sind alle vorläufig (die Spec legt die Payloads nicht fest).

## Ereignisse

| Typ | Zweck | Absender | Empfänger | Status | Fixture | Payload-Schema | Quelle |
|---|---|---|---|---|---|---|---|
| `spec.approved` | Spec ist in SpecLab freigegeben (Gate 1) | SpecLab: internes Domänenereignis `SpecApproved` (`SpecLab/backend/.../shared/events/SpecApproved.java`), kein Versand als Umschlag gefunden | company-mcp (`evidence/EvidenceBuilder.java`, `EvidenceService.java`) | Entwurf | `sdlc-contracts/fixtures/events/valid/spec-approved.json` | fehlt | WS-01 A-8, WS-05 Schritt 1, WS-06 A-2 |
| `task.handoff` | Aufgabe wird an den nächsten Akteur übergeben (Ziel `actor`) | geplant (Pipeline übergibt heute `agent-handoff` ohne Umschlag) | ACTOR (`/api/v1/work/agent-handoff`) | Entwurf | `sdlc-contracts/fixtures/events/valid/task-handoff.json` | fehlt | WS-01 A-8, WS-01 Kontext, WS-05 |
| `task.created` | Aufgabe aus freigegebener Spec angelegt | geplant (ACTOR, WS-06 A-2) | company-mcp | geplant | fehlt | fehlt | WS-06 A-2 |
| `task.done` | Aufgabe abgeschlossen, mit Commits und Merge-Commit | geplant (ACTOR, WS-06 A-2) | company-mcp (`EvidenceBuilder.java`, `TASK_DONE`) | Entwurf | fehlt | fehlt | WS-06 A-2 |
| `review.completed` | Prüfstand hat den Diff gegen Spec und Wiki-Kontext geprüft und den Bericht geschrieben | Pipeline `src/pruefstand/events.py`, aufgerufen aus `handoff_cli` nach dem Schreiben des Berichts (Fallback: Datei in `out/events`) | company-mcp (`EvidenceBuilder.java`, `REVIEW_COMPLETED`) | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/review-completed.json` | `sdlc-contracts/schemas/payloads/review-completed.payload.schema.json` (vorläufig) | WS-05 Schritt 4, WS-06 A-2 |
| `review.started` | Prüfstand hat einen Review-Lauf begonnen (`run_id`) | Pipeline `src/pruefstand/events.py` (`emit_review_started`), aufgerufen aus `handoff_cli` vor dem Review (Fallback: Datei in `out/events`) | company-mcp `POST /api/v1/events`; ausgewertet in `metrics/ReviewEventMetricsRepository.java` | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/review-started.json` | `sdlc-contracts/schemas/payloads/review-started.payload.schema.json` (vorläufig) | WS-05 Schritt 4, WS-23 |
| `review.failed` | Review-Lauf ist abgebrochen, mit `failure_code` | Pipeline `src/pruefstand/events.py` (`emit_review_failed`), aufgerufen aus `handoff_cli` im Fehlerfall (Fallback: Datei in `out/events`) | company-mcp `POST /api/v1/events`; ausgewertet in `metrics/ReviewEventMetricsRepository.java` | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/review-failed.json` | `sdlc-contracts/schemas/payloads/review-failed.payload.schema.json` (vorläufig) | WS-05 Schritt 4, WS-23 |
| `review.feedback` | Befunde sind vom Menschen akzeptiert oder verworfen | geplant (ACTOR, WS-06 A-2). Der Golden Path simuliert den Schritt in `golden-path/run.py` als HTTP-Übergabe an ACTOR, ohne Ereignis | company-mcp (`EvidenceBuilder.java`, `REVIEW_FEEDBACK`) | Entwurf | fehlt | fehlt | WS-05 Schritt 5, WS-06 A-2, WS-07 K-3 |
| `merge.approved` | Menschliche Freigabe zum Merge | geplant (ACTOR, WS-06 A-2) | company-mcp (`EvidenceBuilder.java`, `MERGE_APPROVED`) | Entwurf | fehlt | fehlt | WS-06 A-2, WS-07 K-1 |
| `wiki.updated` | Betroffene Wiki-Seiten sind aktualisiert (`changedSince` = Merge-Basis) | company-brain `WikiService.upsertLocalPage` / `WikiEventHttpAdapter` (`POST /api/local/pages`) | company-mcp `POST /api/v1/events` (`EvidenceBuilder.java`, `WIKI_UPDATED`) | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/wiki-updated.json` | `sdlc-contracts/schemas/payloads/wiki-updated.payload.schema.json` (vorläufig) | WS-05 Schritt 7, WS-06 A-2 |
| `llm.run` | Ein KI-Gateway-Aufruf mit Kosten, Ledger-Eintrag ohne Texte | company-mcp Gateway: `gateway/LedgerWriter.java` erzeugt `LlmRunEvent`; der Puffer `LlmRunEventBuffer` hat im Code keinen Versand (kein Abnehmer gefunden) | company-mcp (`EvidenceService.java`, `EvidenceBuilder.java`) | Entwurf | `sdlc-contracts/fixtures/events/valid/llm-run.json` | `sdlc-contracts/schemas/payloads/llm-run.payload.schema.json` (vorläufig) | WS-03 A-5, WS-06 A-2, WS-07 K-7 |
| `budget.warning` | Gateway-Budget überschreitet die Schwelle (80 %) | company-mcp Gateway: `gateway/BudgetGuard.java` (`eventBuffer.offer`); Puffer ohne Versand im Code | company-mcp | Entwurf | `sdlc-contracts/fixtures/events/valid/budget-warning.json` | `sdlc-contracts/schemas/payloads/budget-warning.payload.schema.json` (vorläufig) | WS-03, WS-23 A-3 |
| `release.deployed` | Release ist nach grünem Health-Check in einer Umgebung ausgeliefert | `sdlc-plattform/.github/workflows/deploy.yml` (Schritt „release.deployed senden“); Golden Path `golden-path/steps/protocol.py` (Modus staging) | company-mcp `POST /api/v1/events` (`evidence/EventController.java`) | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/release-deployed.json` | `sdlc-contracts/schemas/payloads/release-deployed.payload.schema.json` (vorläufig) | WS-22 A-4, WS-12 A-9, WS-06 A-3 |
| `release.rolled_back` | Umgebung läuft nach einem Rollback wieder auf der vorigen Version | `sdlc-plattform/.github/workflows/deploy.yml` (Schritt „release.rolled_back senden“) | company-mcp `POST /api/v1/events` | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/release-rolled-back.json` | `sdlc-contracts/schemas/payloads/release-rolled-back.payload.schema.json` (vorläufig) | WS-22 A-4 und A-6, WS-12 |
| `test.completed` | Ergebnis je Teststufe (unit, service, contract, e2e) mit Zählern und Kriterien-Belegen | `sdlc-plattform/.github/workflows/test-stages.yml` (je Stufe ein Schritt) | company-mcp `POST /api/v1/events` | umgesetzt lokal | `sdlc-contracts/fixtures/events/valid/test-completed.json` | `sdlc-contracts/schemas/payloads/test-completed.payload.schema.json` (vorläufig) | WS-21 A-5, WS-06 A-6 |
| `alert.firing` | Alertmanager meldet einen ausgelösten Alarm | Alertmanager-Webhook an company-mcp `POST /api/v1/incidents/webhook` (`incidents/IncidentWebhookController.java`, Abbildung `incidents/AlertmanagerEventMapper.java`) | company-mcp Ereignisspeicher (`evidence/EventStoreService.java`) | Entwurf | `sdlc-contracts/fixtures/events/valid/alert-firing.json` | `sdlc-contracts/schemas/payloads/alert-firing.payload.schema.json` (vorläufig) | WS-23 A-4 (Name nur im Code, nicht in der Spec) |
| `alert.resolved` | Alertmanager meldet einen aufgelösten Alarm | wie `alert.firing` | wie `alert.firing` | Entwurf | `sdlc-contracts/fixtures/events/valid/alert-resolved.json` | `sdlc-contracts/schemas/payloads/alert-resolved.payload.schema.json` (vorläufig) | WS-23 A-4 (Name nur im Code, nicht in der Spec) |
| `incident.closed` | Incident ist abgeschlossen, mit Ursache und Lehren | geplant (Incident-Werkzeug über Adapter; Auswahl offen, WS-10 T1) | company-mcp (Webhook-Empfänger) | geplant | fehlt | fehlt | WS-10 A-1, A-2 |
| `model.changed` | Gateway hat ein Modell gewechselt, ohne Neustart der aufrufenden Dienste | geplant (Gateway, WS-03; im Code nicht gefunden) | WS-11 (Regressionslauf) | geplant | fehlt | fehlt | WS-03, WS-11 A-3 |
| `skill.publish_requested` | KANON fordert die Veröffentlichung eines Skills an | geplant (KANON; im Code nicht gefunden) | WS-11 (Regressionslauf) | geplant | fehlt | fehlt | WS-11 A-3, WS-08 |

## Hinweise

- `spec.submitted` ist in keiner Spec genannt und daher nicht aufgenommen.
- Die Typen `budget.warning`, `model.changed` und `skill.publish_requested` sind über die Spec-Liste in WS-01 A-8 hinaus aufgenommen, weil sie in Specs oder im Code als Ereignis vorkommen.
- Die Typen `alert.firing` und `alert.resolved` stehen nur im Code (`AlertmanagerEventMapper.java`). WS-23 A-4 beschreibt die Weiterleitung, nennt aber keine Ereignisnamen.

## Lücken zwischen Specs und Code

- **Versand fehlt bei SpecLab und ACTOR**: Pipeline (`review.completed`) sendet seit 13.11. nach jedem Review (Fallback: Datei, wenn kein Empfänger konfiguriert ist); company-brain (`wiki.updated`) sendet nach `POST /api/local/pages` an `COMPANY_MCP_EVENTS_URL` (oder überspringt den Versand ohne Konfiguration). SpecLab und ACTOR senden im Code noch keinen `sdlc-event/v1`; ihr Absender braucht den Outbox-Baustein als Java-Abhängigkeit (Entscheidung offen, siehe `docs/entscheidungsvorlage.md`). Die Empfänger in company-mcp sind vorhanden (`EvidenceBuilder` verarbeitet `spec.approved`, `task.done`, `merge.approved`, `review.completed`, `review.feedback`, `wiki.updated`, `llm.run`).
- **Gateway-Puffer ohne Abnehmer**: `llm.run` und `budget.warning` werden in `LlmRunEventBuffer` gelegt, dort aber nicht versendet. WS-06 wartet auf die Outbox, die im Code nicht existiert.
- **Keine Fixture für Ereignisse mit Code**: `llm.run`, `budget.warning`, `alert.firing` und `alert.resolved` haben Sender-Code, aber keine Fixture im Vertrag. Die Fixture müsste in `sdlc-contracts` angelegt werden. Dieses Register ändert den Vertrag nicht.
- **Übergaben ohne Umschlag**: `task.handoff` und `review.feedback` laufen heute über `agent-handoff` und `review-feedback` (WS-01), nicht über `sdlc-event`.
- **Incident-Adapter nicht gebaut**: `incident.closed` (WS-10) hat weder Adapter noch Empfänger-Code; die Entscheidung T1 ist offen.
- **Modell- und Skill-Auslöser nicht gebaut**: `model.changed` (WS-03) und `skill.publish_requested` (KANON) sind im Code nicht zu finden.
