# WS-24 Ereignis-Feed in company-mcp – Aufgaben

Spec: `specs/24-ereignis-feed.md` · Status: Entwurf (12.12.2026), nichts umgesetzt. Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Spalte `seq` (`bigint`, Sequenz, in derselben Transaktion wie das Speichern) und Indizes `(tenant_id, seq)`, `(tenant_id, event_type, seq)` | company-mcp `db/migration/V<N>__event_feed_seq.sql`, `evidence/EventStoreService` | Migrationstest; bestehende Ereignisse bekommen fortlaufende `seq` | A-1, A-4, A-6 |
| T2 | `GET /api/v1/events` mit `types`, `after`, `limit`, `service`, `environment`, `spec_ref`; Antwort mit `next_cursor` | company-mcp `evidence/EventFeedController` | IT mit Testcontainers: AK-1, AK-4 | A-1, A-3 |
| T3 | App-Rollen `events.read` und `events.read.all`; bis Portcullis M1 Token je Konsument | company-mcp `iam`, Portcullis `roles.yaml` | AK-2 | A-2 |
| T4 | Nebenläufigkeitstest: zwei Transaktionen in umgekehrter Bestätigungsreihenfolge | company-mcp Tests | AK-3 | A-4 |
| T5 | Metriken je Konsument (letzter Abruf, Rückstand) und Sentinel-Alarm „Konsument > 15 min still“ | company-mcp `metrics/`, `observability/alerting/rules/` | Prometheus-Regeltest | A-8 |
| T6 | Konsumentenleitfaden und Beispiel-Client (Java im Starter, Python in `sdlc_auth`) | `sdlc-contracts/docs/feed-konsument.md` | Beispiel-Client-Test gegen lokalen company-mcp | A-7 |
| T7 | Last: 1 Mio. Ereignisse, p95 < 300 ms bei `limit=500` | company-mcp Lasttest | Messprotokoll | A-6 |
