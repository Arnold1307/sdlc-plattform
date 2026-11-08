# WS-07 Wirkungsmessung – Aufgaben

Spec: `specs/07-wirkungsmessung.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Kennzahlendefinitionen als SQL-Sichten über den Ereignisspeicher, mit Mindestgröße 5 Personen | company-mcp `evidence/metrics/` (Flyway-Sichten) | Tests mit Fixture-Ereignissen: K-1…K-8 exakte Werte; Team < 5 → `NULL` | A-1, A-4, AK-2 |
| T2 | Prometheus-Exporter für die Sichten (stündlich) | company-mcp `evidence/metrics/MetricsExporter.java` | Test: `/actuator/prometheus` enthält `sdlc_k3_acceptance_ratio{project=…}` | A-1 |
| T3 | Ausgangswert-Skript: GitLab-MRs und Jira-Issues der letzten 8+ Wochen → K-1, K-2, K-6 | `sdlc-plattform/metrics/baseline.py` | Lauf gegen Testdaten; Ergebnis-CSV | A-2 |
| T4 | Grafana-Dashboard „Wirkung“ als JSON, inkl. Ausgangswertlinie und Hinweis bei zu kleinen Gruppen | `sdlc-plattform/observability/grafana/dashboards/wirkung.json` | AK-1, AK-2 mit Golden-Path-Daten | A-3, AK-1, AK-2 |
| T5 | Monatsbericht aus Grafana-API → Markdown/PDF | `sdlc-plattform/metrics/report.py` | AK-3 mit Testdaten | A-5, AK-3 |
| T6 | K-9: Rückfrage nach Review in ACTOR, Ereignis `review.rating` | ACTOR `frontend`, `backend` | Komponententest: höchstens 1×/Tag | A-6 |
| T7 | Betriebsratsunterlage: Zweck, Kennzahlen, Aggregationsgrenze, Aufbewahrung | `sdlc-plattform/metrics/BETRIEBSRAT.md` | Review Nutzer | A-4 |
