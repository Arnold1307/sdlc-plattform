# WS-25 Anschluss der Bestandsprojekte – Aufgaben

Spec: `specs/25-anschluss-bestandsprojekte.md` · Status (29.12.2026): Commits zu T1 bis T9 liegen auf `main` in den jeweiligen Repos (inkl. `company-brain#15` / `V26` und `ACTOR` `V9`); `sdlc-contracts` ist öffentlich (`v2.2.0`). Sendertests und lokale Suites sind am 29.12. erneut verifiziert (Details in [PROJEKTSTATUS.md](../PROJEKTSTATUS.md)). AK-1 gegen einen echten laufenden `company-mcp`-Stack und Teil B (T10–T14) bleiben offen.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | sdlc-contracts 2.2.0: Felder und Typen aus `docs/sdlc-kette.md` 6.3, Fixtures gültig/ungültig, Tag | `sdlc-contracts/schemas`, `fixtures`, `docs` | Java- und Python-Konformitätstests; alte Fixtures gültig | A-5 |
| T2 | SpecLab: `SpecApproved` um `approvedBy` erweitern; Publisher setzt `approved_by` und `self_approved` | SpecLab `shared/events/SpecApproved`, `workflow/ApprovalService`, `review/ReviewService`, `spec/infrastructure/SpecApprovedEventPublisher` | AK-2 als Test (zuerst rot) | A-2 |
| T3 | SpecLab: `spec.approved` über `java-outbox` statt direktem HTTP; `event_id` beim Einreihen | SpecLab `spec/infrastructure`, Migration `V31__event_outbox.sql` | AK-1 mit Testcontainers und abgeschaltetem Empfänger | A-1 |
| T4 | ACTOR und company-brain: Ereignis-Sender auf `java-outbox` | ACTOR `work/events/SdlcEventPublisher`, company-brain `wiki/adapter/out/WikiEventHttpAdapter` | je ein IT wie AK-1 | A-1 |
| T5 | Prüfstand: Spool-Datei und Wiederholung, Fehlschlag im CI nach drei Versuchen | Pipeline `src/pruefstand/events.py` | pytest | A-1 |
| T6 | Senderprüfung: Schematest je Sender gegen gepinntes `sdlc-contracts` | SpecLab, ACTOR, company-brain, Pipeline, company-mcp | AK-3 | A-3 |
| T7 | company-mcp: Metrik `sdlc_event_schema_violations_total{type,source}` beim Empfang | company-mcp `evidence/EventStoreService` | IT | A-3 |
| T8 | Health-Indikator `sdlcEvents` und Zähler nicht gesendeter Ereignisse in allen Java-Sendern | SpecLab, ACTOR, company-brain | AK-4 | A-4 |
| T9 | SpecLab: `threat_model_required`/`threat_model_present` in `spec.approved` | SpecLab `spec/infrastructure` | AK-5 | A-6 |
| T10 | SpecLab: `idea_ref`, `design_relevant`, `design_ref` (nach Lodestar M1 und Keystone M1) | SpecLab `spec/` | Exporttest | A-6 |
| T11 | ACTOR: Design-Sperre, ADR-Pfad und MADR als PR, Commit-Trailer, Aufgabenimport mit Receipt | ACTOR `work/` | je Test | A-7 |
| T12 | Prüfstand: `register.json`, Crucible-API, Aegis-SARIF; Lizenz- und SBOM-Code abgeben | Pipeline | pytest; Übergangszeit dokumentiert | A-8 |
| T13 | company-brain und ai-learning: Feed-Konsumenten für `design.approved` und `postmortem.published` | company-brain, ai-learning | IT gegen Feed-Fixture | A-9, A-10 |
| T14 | company-mcp: `release_id` beide Formen, `design.approved` vorrangig, neue Lückencodes, Erweiterung `incidents/closed` | company-mcp `evidence/`, `incidents/` | Builder- und IT-Tests | A-11 |
