# WS-11 Regression für Modelle und Skills – Aufgaben

Spec: `specs/11-regression-modelle-skills.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Prüfstand-Fälle sammeln: 30 MRs mit Rechten, doppelte Bewertung, Schlichtung, Aufteilung nach Repo | zugriffsbeschränkter Speicher; Manifest in `Pipeline/eval/regression/` | `pruefstand-regression-eval` läuft auf echtem Satz | A-1, A-6 |
| T2 | Schema `sdlc-eval-run/v1`; Prüfstand schreibt es zusätzlich zur Laufmetadaten-Datei | `sdlc-contracts/schemas/`, Pipeline `regression_run_cli.py` | Schematest | A-2 |
| T3 | Fallsammlungen + Bewerter für SpecLab, ai-learning, contextchat (je CLI im Repo, gleiches Ausgabeformat) | jeweiliges Repo `eval/` | je ein Lauf mit Testmodell `test` | A-1, A-2 |
| T4 | Gateway-Vorschau-Alias (`<alias>@vorschau`) für Läufe mit neuem Modell ohne Produktionswechsel | company-mcp `gateway/` | Test: Vorschau ändert Produktionsalias nicht | A-3 |
| T5 | Orchestrierung: `model.changed`/`skill.publish_requested` → Läufe starten (CI-Job oder Kubernetes-Job), Ergebnisse einsammeln | company-mcp `regression/` | Integrationstest mit Fake-Läufer | A-3 |
| T6 | Schwellen, Status „wartet auf Freigabe“, Freigabe mit Begründung | company-mcp `models/`, KANON Veröffentlichung | AK-1, AK-2 | A-4, AK-1, AK-2 |
| T7 | Kostenschätzung und Limit | company-mcp `regression/` | AK-3 | A-5, AK-3 |
| T8 | Vergleichsanzeige alt/neu | company-mcp `frontend` | Komponententest | A-7 |
