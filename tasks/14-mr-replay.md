# WS-14 Prüfstand-Replay – Aufgaben

Spec: `specs/14-mr-replay.md`. Vor dem Start mit `superpowers:writing-plans` verfeinern. Keine Änderung an `publish_output`, Webhooks oder MR-Schreibwegen.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Fallvertrag `expected.toml` und Scorer-Anbindung an den vorhandenen Regressionslauf | `Pipeline/eval/replay/`, `Pipeline/src/pruefstand/` | pytest: ein synthetischer Treffer, ein Fehlschlag | A-1, A-3, A-4, AK-2 | ✅ |
| T2 | Befehl `pruefstand-replay --engine local` ohne Netzwerk | `Pipeline` CLI | AK-1 auf dem synthetischen Teilsatz | A-3, AK-1 | ✅ |
| T3 | Acht echte, bereits bekannte Fehler aufzeichnen, secret-scannen, außerhalb des Repos ablegen; im Repo das Prüfsummenmanifest | zugriffsbeschränkter Speicher + `eval/replay/manifest.json` | Review: kein Secret im Git-Diff | A-1, A-2 |
| T4 | Agenten-Lauf nur mit freigegebenem Anbieter | `Pipeline` CLI | AK-3 ohne Schlüssel | A-5, AK-3 |
| T5 | Optionaler GitLab-CI-Job, der ohne Instanz und Freigabe überspringt | `Pipeline` CI | AK-4 | A-6, AK-4 |
