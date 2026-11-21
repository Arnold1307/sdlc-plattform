# Plan: Nächste Schritte nach der Gesamtprüfung vom 13.11.2026

> Stand: 13.11.2026 abends. Grundlage: lokale Testläufe und Git-Zustand (siehe `PROJEKTSTATUS.md`, Abschnitt „Arbeitsstand 13.11.2026, Abend“).
> Grundregeln: keine Commits, Pushes oder Remote-Änderungen ohne ausdrückliche Freigabe. Tests zuerst, Rot-Lauf belegen, dann umsetzen. Jeder Commit endet mit `Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>`.

## Ziel

Die lokal umgesetzten Arbeiten sicher in den Repos festhalten, die bekannte Sicherheitslücke im Ereignisspeicher schließen und WS-06 (Nachweis pro Release) in überprüfbaren Schritten bis zum Zusammenbau des Nachweises bringen.

## Phase 0: Entscheidungen (Mensch)

| # | Entscheidung | Warum nötig | Abhängig davon |
|---|---|---|---|
| D1 | Richtiges GitHub-Konto bzw. korrekte Remote-URLs für `Pruefstand`, `veritas`, `sdlc-contracts` | Pushes scheitern mit „Repository not found“ | Phase 5 |
| D2 | Commit-Freigabe je Repo (Liste: company-mcp, SpecLab, sdlc-contracts, sdlc-plattform, Pipeline, Pontix, ACTOR, ai-learning, contextchat) | Arbeitsbäume sind uncommittet, SpecLab-HEAD ist durch doppelte `V16` defekt | Phase 1, 3 |
| D3 | Push-Freigabe für `sdlc-contracts` inkl. Tag `v2.0.0` | Pontix-`main` und Pipeline-CI hängen daran | Phase 5 |
| D4 | Ist `main`-Merge in Pontix/Pipeline (lokal erledigt) so gewollt? | Lokal per Fast-Forward bzw. Merge-Commit | Phase 5 |

Ohne D2 gibt es keine Commits. Phase 1 und 2 sind auch ohne Commit möglich, nur die Ergebnisse bleiben dann im Arbeitsbaum.

## Phase 1: Sicherheit des Ereignisspeichers (company-mcp, ohne Remote)

**Befund:** `POST /api/v1/events` prüft den Mandanten aus `X-SDLC-Tenant-Id` nicht. `sdlc_event.tenant_id` hat keinen Fremdschlüssel auf `tenant(id)`. Wer das Service-Token besitzt, kann Ereignisse unter beliebiger UUID ablegen.

1. **Test zuerst** (`EventStoreIntegrationTest`): Ereignis mit unbekannter Mandanten-UUID → 400, `reason` = `TENANT_UNKNOWN`, keine Zeile in `sdlc_event`. Rot laufen lassen.
2. **Migration korrigieren** (`V20__sdlc_event_store.sql`, noch uncommittet, daher ohne Versionssprung änderbar): `tenant_id UUID NOT NULL REFERENCES tenant(id)`.
3. **Service**: `DataIntegrityViolationException` beim Insert auf den Fremdschlüssel abfangen und als `TENANT_UNKNOWN` zurückgeben. Erst prüfen, ob der Fehler innerhalb der Transaktion sauber abbricht; sonst vorab `SELECT EXISTS` ausführen.
4. **Verifikation:** `./mvnw -o -Dtest=EventStoreIntegrationTest test` (10 Tests), danach volle company-mcp-Suite (`./mvnw -o test`, erwartet 366 Tests, 0 Fehler).

## Phase 2: WS-06 Kern (ohne Remote)

### 2a. T3 Outbox (sdlc-contracts, `java-outbox/`)

Zweck: Absender senden „mindestens einmal“ über eine lokale Outbox-Tabelle (Spec A-2).

1. Tests zuerst: Empfänger antwortet 503 → Eintrag bleibt und wird erneut versendet; nach 2xx wird der Eintrag gelöscht; gleiche `event_id` wird nicht doppelt gespeichert.
2. Umsetzung: Tabelle `sdlc_outbox`, Scheduler, Wiederholung mit Backoff, Versand über eine Schnittstelle `EventSender`.
3. Verifikation: `mvn -B -o verify` in `sdlc-contracts/java-outbox` (bzw. Modul-Pfad, siehe Spec).

### 2b. T6 Zusammenbau (company-mcp, `evidence/EvidenceBuilder`)

1. Tests zuerst mit den Fixtures aus `sdlc-contracts/fixtures/evidence/`: AK-1 (vollständiger Nachweis), AK-2 (Merge ohne Prüfbericht → Lücke `MERGE_WITHOUT_REVIEW_REPORT`), AK-4 (doppeltes Ereignis erscheint einmal).
2. Lückenregeln: Merge ohne Bericht, Kriterium ohne Beleg, Spec ohne Freigabe, Merge ohne menschliche Freigabe.
3. Kanonisches JSON und Hash nach der Regel aus dem Schema (`integrity.hash`), Kette über `previous_hash`.
4. Hinweis: Die Fixture-Hashes müssen mit dem Builder übereinstimmen. Test dafür vorhanden (`test_integrity_hash_matches_canonical_form`); Java-Seite spiegeln.

### 2c. T7 und T8

- T7: Endpunkte `GET /api/v1/evidence/releases/{id}` (JSON), `.html`, `.pdf`. Rechte `AUDITOR`. MockMvc-Tests: ohne Rolle 403, Formate 200.
- T8: CLI `sdlc-evidence verify` im Python-Paket (`evidence_cli.py`). AK-3 als pytest: manipuliertes Feld → `HASH_MISMATCH`, Exit-Code ≠ 0.

## Phase 3: Absender (mehrere Repos, nur nach D2)

Reihenfolge nach Abhängigkeit, je Repo eigener Commit:

1. **company-mcp** Gateway `llm.run` (T4, Teil): Ereignis über die Outbox ausgeben.
2. **SpecLab** `spec.approved` (an `SpecApproved` hängen) und ACTOR `task.*`, `review.feedback`, `merge.approved` (T4). Je ein Test: Domänenereignis → Outbox-Eintrag mit `spec_ref` und `trace_id`.
3. **Pipeline** `review.completed` in `handoff_cli` und **Alt-Wiki** `wiki.updated` (T5). Bei Fehler Datei in `out/`.

Wichtig: SpecLab und ACTOR haben uncommittete Änderungen. Diese Phase erst nach Commit-Freigabe, sonst mischen sich Änderungen.

## Phase 4: Golden Path

1. `golden-path/steps/evidence.py` als Schritt 8 (T10): Nachweis abrufen, AK-1 prüfen.
2. Lauf mit `--check-trace` gegen den Docker-Stack, ohne Volume-Reset.
3. Realer CI-Lauf auf GitHub nur nach D1 und D3. Bis dahin „lokal belegt, CI offen“ ausweisen.

## Phase 5: Remote und Veröffentlichung (nur nach D1 und D3)

1. `sdlc-contracts`: Push `main` (2 Commits), Tag `v2.0.0`. Danach Tag `v1.0.0` bestätigen.
2. `Pipeline/main` (`ed18fc9`) und `Pontix/main` (`949b644`) pushen, als Fast-Forward, ohne Force.
3. Pipeline-CI-Pin von `9bf158a` auf den gepushten Commit bzw. Tag umstellen.
4. company-mcp-CI mit Tag `v1.0.0` in GitHub Actions einmal ausführen.

## Phase 6: Nebenpfade (eigene Entscheidung nötig)

- **WS-19 T1:** Flyway-Upgrade mit DB-Snapshot. Braucht einen repräsentativen Snapshot, den es in den Repos nicht gibt.
- **WS-19 T5 (SpecLab responsive):** Screenshots und Rollenbreiten-Prüfung.
- **WS-03 Gateway:** Tarif- und Auth-Abgleich mit der Spec, Consumer-Umstellung T11–T14, Euro-Budget, Embeddings/Messages.
- **SpecLab `ModularityTest`:** `ProjectService` ist per `@NamedInterface` breit exponiert. Langfristig Event oder engerer Port (Regel in `SpecLab/CLAUDE.md`).
- **Außerhalb des Codes:** company-brain-Spec-Freigabe, WS-17 Datenschutzbeschluss, ADR E1 (WS-08), WS-14 Replay (GitLab-Testinstanz, Modell-Schlüssel).

## Verifikation je Phase

| Phase | Befehl | Erwartung |
|---|---|---|
| 1 | `./mvnw -o test` in `company-mcp/backend` | 367 Tests, 0 Fehler (erreicht; vorher 365, plus 2 neue Mandanten-Tests) |
| 2a | `mvn -B -o verify` in `sdlc-contracts/java-outbox` | grün, Retry-Test enthalten |
| 2b/2c | `./mvnw -o test`, `python -m pytest -q` in `sdlc-contracts/python` | AK-1 bis AK-4 grün; 79+ Tests |
| 3 | jeweilige Suite je Repo | keine Regression gegenüber Baseline in `PROJEKTSTATUS.md` |
| 4 | `python run.py ... --check-trace` | Tempo liefert alle Dienste inkl. `pruefstand` |

Baseline (13.11.2026, lokal): company-mcp 365, sdlc-contracts Python 79, Pipeline 325, golden-path 20, SpecLab Frontend 238, Pontix Frontend 533, Pontix Backend 1441, ACTOR 167, ai-learning 907.

## Risiken

- **Uncommittete Arbeit:** Bis zum Commit kann sie beim Wechseln von Branches verloren gehen oder kollidieren. Deshalb D2 früh.
- **SpecLab-HEAD defekt:** Ohne Commit der `V27`-Umbenennung sind alle SpecLab-Backend-Tests auf dem Remote-Stand rot.
- **Pontix-`main` ohne veröffentlichten Vertrag:** Nicht pushen, bevor D3 erledigt ist.
- **Token und Mandanten:** Das Service-Token wird über eine einzige Umgebungsvariable geprüft. Der Mandanten-Check (Phase 1) schließt die schwerste Lücke, nicht alle.

## Abnahme dieses Plans

- Phase 1 abgeschlossen, Tests belegen die Fremdschlüssel-Prüfung.
- Phase 2 abgeschlossen, AK-1 bis AK-4 und AK-3 (CLI) grün.
- Phasen 3 bis 5 starten erst nach den jeweiligen Freigaben, Stand in `PROJEKTSTATUS.md` nach jeder Phase aktualisiert.
