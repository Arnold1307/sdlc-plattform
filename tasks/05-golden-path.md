# WS-05 Golden Path – Aufgaben

Spec: `specs/05-golden-path.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Demo-Daten: Spec „Passwort zurücksetzen“ als SpecLab-Seed (über API anlegbar, nicht als Flyway-Seed), Demo-Repo mit Basis- und Umsetzungs-Commit, Tests mit `AK-1..3`, vorbereitete KI-Antworten | `golden-path/demo/spec.json`, `golden-path/demo-repo/` (Git-Bundle), `golden-path/llm-answers/` | Demo-Repo-Tests laufen lokal grün | Ablauf 1, 3 | ✅ |
| T2 | Compose-Datei mit Healthchecks, getrennten Datenbanken, Profilen `obs` und `auth` | `golden-path/compose.yml`, `.env.example` | `docker compose config` OK; `up --wait` healthy (SpecLab/ACTOR/Alt-Wiki) | A-1 | ✅ |
| T3 | SpecLab: Schalter für vorbereitete KI-Antworten im Golden Path (heute nur im Test-Sourceset) – entweder Gateway-Alias `test` (WS-03) oder ein Profil `golden-path`, das in Produktion beim Start abgelehnt wird | SpecLab `ai/` | Test: Profil `golden-path` + Produktionsmarker → Start bricht ab | A-2 | ✅ |
| T4 | `run.py` Schritte 1–2 (SpecLab anlegen, freigeben, exportieren; ACTOR-Import mit `X-SDLC-Event-Id`) inkl. Fehlerausgabe | `golden-path/run.py`, `golden-path/steps/` | AK-3 als Testlauf mit gestopptem ACTOR | A-3, A-5, AK-3 | ✅ `--steps-1-2` |
| T5 | Schritte 3–5: Diff erzeugen, `pruefstand-change` und `pruefstand-handoff` (Container oder `pip install`), Review-Feedback per API | `golden-path/steps/review.py` | Receipt `accepted` für Handoff und Feedback | Ablauf 3–5 | ✅ `--steps-3-5` |
| T6 | Schritte 6–7: Merge im Demo-Repo, Alt-Wiki-Aktualisierung mit `changedSince`, Prüfung der Seite auf Spec-Referenz. Alt-Wiki braucht dafür einen Endpunkt oder CLI-Aufruf, der Spec-Referenz annimmt und in Seiten-Metadaten schreibt | `wiki/` (neu: Metadatum `spec_ref`), `golden-path/steps/wiki.py` | Vitest in Alt-Wiki: Aktualisierung mit `spec_ref` speichert es; AK-2 im Lauf | Ablauf 6–7, AK-2 | ✅ `--steps-6-7` |
| T6b | *(21.11.2026)* Alt-Wiki aus dem Golden Path entfernt: `--steps-6-7` heißt jetzt `--step-6` (nur Merge), `steps/wiki.py` ist durch `steps/merge.py` ersetzt. Die Wiki-Seite mit `spec_ref` in company-brain ist offen (Schreib-Endpunkt, Dienst-Token, Tracing, `wiki.updated`). | `golden-path/run.py`, `golden-path/steps/merge.py` | Unit-Tests 34/34 | AK-2 | offen |
| T7 | Schritt 8 und Laufprotokoll `out/<datum>-lauf.json`; `--pause` | `golden-path/run.py` | Protokoll gegen kleines JSON-Schema geprüft | A-4, A-8 | ✅ `--steps-8` |
| T8 | Wiederholbarkeit: Lauf erzeugt eindeutige `ref` (Zeitstempel-Suffix) | `golden-path/run.py` | zwei Läufe nacheinander grün | A-6 | ✅ |
| T9 | Trace-Prüfung im Profil `obs`: `run.py --check-trace` fragt Tempo-API nach Spans der vier Dienste | `golden-path/steps/trace.py` | AK-4 | AK-4 | ✅ lokal 13.11.2026: Lauf `2026-11-13T185042Z-45b09a3f` → `trace.tempo: accepted`, Dienste speclab, actor, Alt-Wiki-Hub, pruefstand; Tempo-Trace als `out/2026-11-13T185042Z-45b09a3f-tempo-trace.json`. Ursache des früheren Fehlens: Prüfstand-Exporter bekam `…/v1/traces` als Basis (404). Behoben in `steps/review.py`; Regressionstest in `tests/test_review_runtime.py` |
| T10 | Nächtlicher CI-Workflow, baut Images aus `main` der Repos, lädt `out/` als Artefakt hoch | `sdlc-plattform/.github/workflows/golden-path.yml` | erster Lauf grün, < 15 min | A-7, AK-1 | Workflow vorhanden; letzter CI-Lauf nicht verifizierbar (GitHub CLI lieferte HTTP 404) |
| T11 | Vorführanleitung (5 Minuten) | `golden-path/VORFUEHRUNG.md` | Probelauf mit `--pause` | A-8 | ✅ |
