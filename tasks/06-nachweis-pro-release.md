# WS-06 Nachweis pro Release – Aufgaben

Spec: `specs/06-nachweis-pro-release.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern. Neues Modul company-mcp `evidence/`.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Schema `sdlc-evidence-v1.schema.json` und Beispiel-Fixtures (vollständig, mit Lücken) | `sdlc-contracts/schemas/`, `fixtures/evidence/` | Schematest | Inhalt, A-4 |
| T2 | Ereignisspeicher: Tabelle (unveränderlich, `event_id` eindeutig), `POST /api/v1/events`, Indizes | company-mcp `evidence/EventStore*` | Tests: Duplikat → `duplicate`-Receipt, AK-4; ungültiges Ereignis → `rejected` | A-1, AK-4 |
| T3 | Outbox-Baustein für Java-Absender (Tabelle + Scheduler + Wiederholung) in `sdlc-contracts` Java-Modul `sdlc-outbox` | `sdlc-contracts/java-outbox/` | Test: Empfänger 503 → erneuter Versand, nach Erfolg gelöscht | A-2 |
| T4 | Absender anbinden: SpecLab `spec.approved` (an `SpecApproved`-Domänenereignis hängen), ACTOR (`task.*`, `review.feedback`, `merge.approved`), Gateway `llm.run` (aus WS-03 T4) | jeweilige Repos | je ein Test: Domänenereignis → Outbox-Eintrag mit korrektem `spec_ref` und `trace_id` | A-2 |
| T5 | Absender Prüfstand (`review.completed`, in `handoff_cli`) und openwiki (`wiki.updated`) | Pipeline, openwiki | pytest / Vitest: Ereignis wird gesendet bzw. bei Fehler als Datei in `out/` abgelegt | A-2 |
| T6 | Zusammenbau: Ereignisse nach Release-Umfang sammeln, Lückenregeln (Merge ohne Bericht, Kriterium ohne Beleg, Spec ohne Freigabe, Merge ohne menschliche Freigabe), kanonisches JSON, Hash, Kette | company-mcp `evidence/EvidenceBuilder.java` | Tests mit Fixture-Ereignissen: AK-1-Inhalt; AK-2 Lücke | A-3, A-5, AK-1, AK-2 |
| T7 | Endpunkte JSON/HTML/PDF (HTML aus Template, PDF mit OpenHTMLtoPDF) und Rechte `AUDITOR` | company-mcp `evidence/EvidenceController.java` | MockMvc: ohne Rolle 403; Formate liefern 200 | A-4, A-7 |
| T8 | CLI `sdlc-evidence verify` im Python-Paket | `sdlc-contracts/python/src/sdlc_contracts/evidence_cli.py` | AK-3 als pytest | A-6, AK-3 |
| T9 | Oberfläche „Nachweise“ (Liste, Ampel, Download) | company-mcp `frontend` | Komponententest + Playwright | A-8 |
| T10 | Golden Path erweitern: Schritt 8 ruft Nachweis ab und prüft AK-1 | `sdlc-plattform/golden-path/steps/evidence.py` | Golden-Path-Lauf grün | AK-1 |
| T11 | Muster-Nachweis für Vertrieb/Vorführung (PDF aus Golden Path) | `sdlc-plattform/golden-path/out/` | Review | USP |
