# WS-06 Nachweis pro Release – Aufgaben

Spec: `specs/06-nachweis-pro-release.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern. Neues Modul company-mcp `evidence/`.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Schema `sdlc-evidence-v1.schema.json` und Beispiel-Fixtures (vollständig, mit Lücken) | `sdlc-contracts/schemas/`, `fixtures/evidence/` | Schematest | Inhalt, A-4 |
| T2 | Ereignisspeicher: Tabelle (unveränderlich, `event_id` eindeutig), `POST /api/v1/events`, Indizes | company-mcp `evidence/EventStore*` | Tests: Duplikat → `duplicate`-Receipt, AK-4; ungültiges Ereignis → `rejected` | A-1, AK-4 |
| T3 | Outbox-Baustein für Java-Absender (Tabelle + Scheduler + Wiederholung) in `sdlc-contracts` Java-Modul `sdlc-outbox` | `sdlc-contracts/java-outbox/` | Test: Empfänger 503 → erneuter Versand, nach Erfolg gelöscht | A-2 |
| T4 | Absender anbinden: SpecLab `spec.approved` (an `SpecApproved`-Domänenereignis hängen), ACTOR (`task.*`, `review.feedback`, `merge.approved`), Gateway `llm.run` (aus WS-03 T4) | jeweilige Repos | je ein Test: Domänenereignis → Outbox-Eintrag mit korrektem `spec_ref` und `trace_id` | A-2 |
| T5 | Absender Prüfstand (`review.completed`, in `handoff_cli`) und Alt-Wiki (`wiki.updated`) | Pipeline, Alt-Wiki | pytest / Vitest: Ereignis wird gesendet bzw. bei Fehler als Datei in `out/` abgelegt | A-2 |
| T6 | Zusammenbau: Ereignisse nach Release-Umfang sammeln, Lückenregeln (Merge ohne Bericht, Kriterium ohne Beleg, Spec ohne Freigabe, Merge ohne menschliche Freigabe), kanonisches JSON, Hash, Kette | company-mcp `evidence/EvidenceBuilder.java` | Tests mit Fixture-Ereignissen: AK-1-Inhalt; AK-2 Lücke | A-3, A-5, AK-1, AK-2 |
| T7 | Endpunkte JSON/HTML/PDF (HTML aus Template, PDF mit OpenHTMLtoPDF) und Rechte `AUDITOR` | company-mcp `evidence/EvidenceController.java` | MockMvc: ohne Rolle 403; Formate liefern 200 | A-4, A-7 |
| T8 | CLI `sdlc-evidence verify` im Python-Paket | `sdlc-contracts/python/src/sdlc_contracts/evidence_cli.py` | AK-3 als pytest | A-6, AK-3 |
| T9 | Oberfläche „Nachweise“ (Liste, Ampel, Download) | company-mcp `frontend` | Komponententest + Playwright | A-8 |
| T10 | Golden Path erweitern: Schritt 8 ruft Nachweis ab und prüft AK-1 | `sdlc-plattform/golden-path/steps/evidence.py` | Golden-Path-Lauf grün | AK-1 |
| T11 | Muster-Nachweis für Vertrieb/Vorführung (PDF aus Golden Path) | `sdlc-plattform/golden-path/out/` | Review | USP |

## Arbeitsstand

### Nachweis 26.11.2026 (A-3 Automatischer Bau + T4/T5 Absender)

- **A-3 Automatischer Nachweis-Bau umgesetzt (`company-mcp`):** `EventStoreService` emittiert nach Commit neu akzeptierter `release.deployed`-Ereignisse `ReleaseDeployedStoredEvent`; `EvidenceAutoBuildListener` (`company-mcp.evidence.auto-build-on-deploy: true` als Standard) baut automatisch Revision 1 (`system:release.deployed`), normiert `prod` → `production` und schützt Event-Intake gegen unvollständige Payloads oder Bau-Konflikte (`EvidenceAutoBuildListenerTest` 3/3 + `EvidenceAutoBuildIntegrationTest` 2/2 grün). Duplikate (AK-4) erzeugen keine zusätzliche Revision; manuelles `:build` verkettet Revision 2 weiterhin per `previous_hash`.

### Aktueller Code- und Nachweisstand 14.11.2026

Die nachfolgenden früheren Einträge mit „lokal“ oder „nicht committet“ sind historische Arbeitsnotizen und kein aktueller Git-Status. Die Quellstände für **T6** (EvidenceBuilder), **T7** (Evidence-Endpunkte und AUDITOR-Rechte), **T8** (`sdlc-evidence verify`) und **T10** (Golden-Path-Schritt 8) sind inzwischen in den jeweiligen `main`-Branches committet und gepusht. Die alte Aussage, die `AUDITOR`-Rolle fehle im Enum, ist überholt; sie wurde ergänzt.

Das bestätigt keinen neuen Testlauf und keinen Live-End-to-End-Nachweis. Insbesondere ist T10 laut vorhandener Dokumentation nicht gegen einen laufenden company-mcp-Dienst abgenommen; T3 hat weiterhin keine Scheduler-/Relay-Einbindung in einem Dienst und die Absenderanbindung aus T4 bleibt offen.

### Nachprüfung 14.11.2026

Der frühere Eintrag „lokal, nicht committet“ ist überholt: Schema/Fixtures/CLI und Java-Outbox liegen inzwischen auf `sdlc-contracts/main`; Event Store, EvidenceBuilder, Evidence-Endpunkte und Auditor-Rolle liegen auf `company-mcp/main`. Die Outbox bleibt ein wiederverwendbarer Baustein, keine SpecLab-Senderintegration: Dienst-Scheduler und SpecLab/ACTOR-Absender sind weiterhin offen. Die tatsächlichen Release- und Rollback-Sender sind in `sdlc-plattform/.github/workflows/deploy.yml` vorhanden; die Umgebungskonfiguration und ein echter Lauf sind nicht damit belegt. Details zu notwendigen ACTOR-Zielparametern stehen in `docs/superpowers/plans/2026-11-14-sdlc-naechste-schritte.md`.

Diese Einordnung bestätigt keine zuvor berichteten Testzahlen erneut; die ursprünglichen Testprotokolle bleiben historische lokale Nachweise.

### Historische Arbeitsnotizen vom 13.11.2026

Die folgenden Einzelpunkte beschreiben den damaligen Checkout und sind durch die Abschnitte „Aktueller Code- und Nachweisstand“ sowie „Nachprüfung 14.11.2026“ zu ersetzen, soweit sie widersprechen.

- **T1 erledigt (lokal, nicht committet):** `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json`; Fixtures `fixtures/evidence/valid/{complete,with-gaps}.json` (Kette über `integrity.previous_hash`) und sechs `invalid/`-Fälle; Test `python/tests/test_evidence.py`: 16 Tests grün, `sdlc-contracts`-Python-Suite 79/79. Hash-Regel: SHA-256 über `json.dumps(doc ohne integrity.hash, sort_keys=True, separators=(',',':'), ensure_ascii=False)`. Spec-Checksumme aus `SPEC-GP-PASSWD` übernommen; Review-Report-Hash ist ein Platzhalter-Fixture.
- **T2 umgesetzt (lokal, nicht committet):** `company-mcp` Migration `V20__sdlc_event_store.sql`, `EventStoreService`, `EventController` (`POST /api/v1/events`), Freigabe in `SecurityConfig`, Abhängigkeit `sdlc-contracts:1.0.0`, CI-Checkout des Tags `v1.0.0`. `EventStoreIntegrationTest`: 8 Tests grün (Annahme 201, Duplikat 200 ohne zweite Zeile, Konflikt 409, Schema-Fehler 400, unbekanntes Feld 400, fehlendes Token 401, fehlender Mandant 400, Unveränderlichkeit per Berechtigung und Trigger). Gesamte company-mcp-Suite: 365 Tests grün.
- **T2 Mandanten-Fall getestet:** Gleiche `event_id` in fremdem Mandanten ergibt 409 `EVENT_ID_CONFLICT`, keine zweite Zeile, RLS blendet die Zeile für den Fremdmandanten aus. Der Test (`sameEventIdInOtherTenant_is_conflict_and_is_not_stored_again`) war beim ersten Lauf grün, das Verhalten war also schon korrekt; der Test sichert es ab. `EventStoreIntegrationTest`: 9 Tests grün.
- **Mandantenprüfung (Plan Phase 1):** Unbekannter Mandant wird abgewiesen (`TENANT_UNKNOWN`, HTTP 400), Fremdschlüssel `sdlc_event.tenant_id → tenant(id)` in `V20`. Test `unknownTenant_is_rejected_with_400_and_nothing_is_stored` zuerst rot (201), dann grün. `EventStoreIntegrationTest`: 10 Tests grün; company-mcp gesamt 367 Tests grün.
- **Offen in T2:** CI-Checkout des Tags nicht in GitHub Actions ausprobiert.
- **T8 erledigt (lokal, nicht committet):** `sdlc-contracts/python/src/sdlc_contracts/evidence_cli.py`, Einstiegspunkt `sdlc-evidence verify <datei> [--previous <datei>]`. Prüft `HASH_MISMATCH`, `CHAIN_MISMATCH`, `STATUS_INCONSISTENT`, `INVALID_JSON`, `MISSING_INTEGRITY`; Exit 0/1/2. AK-3 als Test (`test_tampered_field_reports_hash_mismatch_with_non_zero_exit`), zuerst rot (Modul fehlte), dann grün; 8 Tests. Nicht enthalten: Abgleich der Spec-Prüfsummen gegen SpecLab. Nebenbei: pytest prüft jetzt den Quellstand (`pythonpath = ["src"]`) statt einer installierten Paketkopie; Python-Suite 87/87.
- **T3 weitgehend (committet und gepusht, Stand 14.11.2026):** Modul `sdlc-contracts/java-outbox` (`de.sdlc:sdlc-outbox:0.1.0`) enthält Relay mit Backoff (2 s bis 5 min), Dead-Letter bei 4xx, In-Memory- und JDBC-Speicher. **Noch offen:** expliziter Release-Tag und Veroeffentlichung fuer Zielsysteme sowie Scheduler-Einbindung in einem Dienst und Anbindung der Absender (T4). Claiming/Locking (`FOR UPDATE SKIP LOCKED`, 2-Minuten-Lease), Backoff (2 s bis 5 min), Retry fuer Netzwerkfehler/Timeout/5xx/429, Dead-Letter fuer permanente 4xx bzw. rejected/ungueltige Receipt und mindestens-einmal-Semantik sind implementiert und im Modul-README dokumentiert; dies ersetzt keinen Dienst- oder ACTOR-Laufzeitnachweis.
- **T6 umgesetzt (lokal, nicht committet):** `EvidenceBuilder` mit `EvidenceEvent`, `EvidenceDocument`, `EvidenceCanonicalJson` in `company-mcp` (`de.papplic.ccr.evidence`). 11 Tests grün, Hash stimmt mit `complete.json` überein; AK-1, AK-2, AK-4 und die Lückenregeln abgedeckt. Offen: Merge-Lücke nutzt `TASK-x / <commit>` als subject (Fixture-Format, Spec sagt nur Commit; bitte bestätigen); Belege stammen aus `review.completed`, `with-gaps.json` enthält aber Belege ohne Review (Quelle mit Fixture-Autor klären); Kosten pro Spec fehlen (kein Schemafeld).
- **T7 umgesetzt (lokal):** `GET /api/v1/evidence/releases/{id}` (JSON), `.html`, `.pdf`, `POST …:build` mit Revisionen (Migration `V21`, append-only, RLS). Rechte: Lesen `AUDITOR` oder `ADMIN`, Bauen `ADMIN`; Rolle `AUDITOR` fehlt noch im Enum `iam.Role` (nur Konstante). Projektmitglieder bewusst ohne Leserecht. PDF per openhtmltopdf 1.0.10 (POM-Eintrag vorhanden). Offen: PDF-Renderer liefert kein wohlgeformtes XHTML, Umgehung `toXhtml()` im Controller (Korrektur läuft); Build nur manuell (A-3 automatischer Bau fehlt).
- **T10 umgesetzt (lokal):** Golden-Path-Schritt 8 (`golden-path/steps/evidence.py`) baut und prüft den Nachweis gegen AK-1; nur im Modus `GOLDEN_PATH_RELEASE_MODE=staging`, Anmeldung per Bearer-PAT aus `GOLDEN_PATH_COMPANY_MCP_TOKEN`. 8 neue Tests, Suite 36/36. Nicht gegen einen laufenden company-mcp getestet.
- **Offen:** T4/T5 (Absender, gesperrt bis Commit-Freigabe), T11 (Muster-PDF, läuft im Subagent), Rolle `AUDITOR` im Enum.
