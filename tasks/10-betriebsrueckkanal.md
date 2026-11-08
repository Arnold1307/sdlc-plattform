# WS-10 Rückkanal aus dem Betrieb – Aufgaben

Spec: `specs/10-betriebsrueckkanal.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Incident-Werkzeug festlegen (Flightdeck vorhanden? sonst Jira Service Management) und Runbook schreiben | `sdlc-plattform/betrieb/INCIDENT-RUNBOOK.md` | Nutzer nimmt an | A-2, A-7 |
| T2 | Ereignistyp `incident.closed` mit Nutzlastschema | `sdlc-contracts/schemas/payloads/incident-closed.schema.json` | Schematest | A-1 |
| T3 | Webhook-Empfänger + Adapter für das gewählte Werkzeug, Signaturprüfung | company-mcp `incident/` | Tests: gültige Signatur → Ereignis; ungültig → 401; Duplikat → einmal (AK-3) | A-2, AK-3 |
| T4 | Spec-Zuordnung über Nachweis, Kandidatenliste + Bestätigung in der Oberfläche | company-mcp `incident/`, `frontend` | AK-2 | A-3, AK-2 |
| T5 | company-skill-path: Verbraucher für `incident.closed` → Regelvorschlag → KANON-Vorschlag | company-skill-path `backend` | Test mit WireMock (Gateway, KANON) | A-4 |
| T6 | ai-learning: Verbraucher → unveröffentlichter Entwurf mit Quiz | ai-learning `backend` | Test: Entwurf existiert, anonym nicht sichtbar | A-5 |
| T7 | SpecLab: Hinweis an Spec-Version (neue Tabelle, Anzeige in `features/spec`) | SpecLab | API- und Komponententest | A-6 |
| T8 | Ende-zu-Ende: Golden Path optionaler Schritt 9 „Incident“ | `sdlc-plattform/golden-path/steps/incident.py` | AK-1 | AK-1 |
