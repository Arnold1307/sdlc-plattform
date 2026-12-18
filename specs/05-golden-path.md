# WS-05: Golden Path Ende-zu-Ende

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-01 (Verträge, Empfangsbestätigung), WS-02 (Trace); WS-03 und WS-04 optional (ohne sie: Alias-Test-Antworten direkt im Dienst, Service-Tokens)

## Problem

Alle Übergaben sind einzeln vorhanden, aber **nie zusammen mit laufenden Diensten** gelaufen (`PROJEKTSTATUS.md`, Querschnitt; `VERBESSERUNGSPLAN.md`, Punkt 2). Der zentrale Nutzen des Portfolios ist damit eine Hypothese.

Vorhandene Bausteine:
- SpecLab exportiert `factory-spec/v1` (`SpecExportController`).
- ACTOR importiert (`POST /api/v1/work/specs/import`) und nimmt Übergaben und Review-Feedback an (`/agent-handoff`, `/tasks/{taskId}/review-feedback`).
- Prüfstand prüft lokal: `pruefstand-change --diff … --spec … --output …`, übergibt mit `pruefstand-handoff --deliver-url` an ACTOR und liest Wiki-Kontext aus `PRUEFSTAND_WIKI_DIR`.
- company-brain löst commit-genaue Wiki-Referenzen auf (`/api/ref` mit `since`) und nimmt über `POST/GET /api/local/pages` (`X-Company-Brain-Token`) Wiki-Seiten mit `spec_ref` entgegen, inklusive Versand von `wiki.updated`.

## Ziel

Ein Befehl startet alle beteiligten Dienste mit Demo-Daten und spielt den kompletten Ablauf durch. Ein automatischer Test prüft jede Übergabe anhand ihrer Empfangsbestätigung. Der Lauf läuft nachts in CI und dient als Vorführung.

## Ablauf (Soll)

1. **SpecLab:** Demo-Spec „Passwort zurücksetzen“ (3 Akzeptanzkriterien, eines kritisch) wird angelegt, Gate 1 freigegeben, als `factory-spec/v1` exportiert. Ereignis `spec.approved`.
2. **ACTOR:** importiert die Spec, legt Aufgaben je Kriterium an. Empfangsbestätigung `accepted`.
3. **Umsetzung:** Ein vorbereiteter Commit im Demo-Repo `golden-path/demo-repo` (Git, lokal) setzt die Aufgaben um; Tests im Demo-Repo verweisen auf `AK-1`…`AK-3`. (Kein echter Coding-Agent im Pflichtlauf; ein Agentenlauf ist eine optionale Variante.)
4. **Prüfstand:** prüft den Diff gegen die Spec und den Wiki-Kontext, schreibt den Bericht, übergibt an ACTOR. Empfangsbestätigung `accepted`. Ereignis `review.completed`.
5. **ACTOR:** Mensch (im Test simuliert über API) akzeptiert/verwirft Befunde → `review-feedback`. Ereignis `review.feedback`.
6. **Merge:** Commit wird in `main` des Demo-Repos übernommen.
7. **company-brain:** aktualisiert die betroffenen Seiten (`POST /api/local/pages`, `changedSince` = Merge-Basis) und prüft sie über `GET /api/local/pages?ref=…`. Ereignis `wiki.updated`.
8. **Nachweis:** Ereignis `release.deployed` (simuliert) löst den Nachweis aus (WS-06, sobald vorhanden).

## Anforderungen

- **A-1** `golden-path/compose.yml` startet: Postgres (je Dienst eigene Datenbank), SpecLab, ACTOR, company-brain, company-mcp (wenn WS-03 fertig), Mock-OIDC (wenn WS-04 fertig), Observability-Stack (WS-02) optional per Profil `obs`.
- **A-2** Alle KI-Aufrufe nutzen vorbereitete Antworten (SpecLab-Testgateway-Prinzip bzw. Gateway-Alias `test`). Kein API-Schlüssel nötig, Lauf ist deterministisch.
- **A-3** `golden-path/run.py` (Python, nur Standardbibliothek + `sdlc-contracts`) führt Schritte 1–8 per HTTP/CLI aus und prüft nach jedem Schritt die Empfangsbestätigung und den Zustand im Zielsystem.
- **A-4** Ein Lauf hat eine `trace_id`; alle Schritte nutzen sie. Am Ende schreibt `run.py` `golden-path/out/<datum>-lauf.json` mit Schritt, Status, Dauer, `event_id`, Receipt.
- **A-5** Ein Fehler in einem Schritt bricht den Lauf mit Exit-Code ≠ 0 ab und nennt Schritt, Dienst, HTTP-Status und Receipt-Grund.
- **A-6** Zweiter Lauf hintereinander gegen dieselben Dienste ist möglich (neue Spec-Version oder neue `ref`), ohne Datenbank-Reset.
- **A-7** CI: wöchentlicher (montags 02:00 UTC, zusätzlich manuell startbar; bis 19.11.2026 nächtlich) Workflow im Repo `sdlc-plattform` baut die Dienste aus ihren `main`-Ständen und führt den Lauf aus. Laufzeit < 15 Minuten.
- **A-8** Vorführmodus: `run.py --pause` hält nach jedem Schritt an und gibt die URL der passenden Oberfläche aus.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein frischer Rechner mit Docker
- **Wenn** `docker compose -f golden-path/compose.yml up -d` und `python golden-path/run.py` laufen
- **Dann** endet der Lauf mit Exit-Code 0 und alle Schritte haben `accepted`

### AK-2
- **Gegeben** ein erfolgreicher Lauf
- **Wenn** die Spec-Referenz in ACTOR, im Prüfstand-Bericht und in der company-brain-Seite verglichen wird
- **Dann** stimmen `ref`, `version` und `checksum` überall überein

### AK-3
- **Gegeben** ACTOR ist gestoppt
- **Wenn** der Lauf Schritt 2 erreicht
- **Dann** bricht er mit Exit-Code ≠ 0 und der Meldung „Schritt 2 (ACTOR): nicht erreichbar“ ab

### AK-4
- **Gegeben** der Observability-Stack läuft (Profil `obs`)
- **Wenn** der Lauf fertig ist
- **Dann** zeigt Tempo einen Trace mit Spans aus SpecLab, ACTOR, Prüfstand und company-brain

## Nicht-Ziele

- Keine echte GitLab-Instanz und kein echter Coding-Agent im Pflichtlauf (Replay echter MRs ist Punkt 1 im Verbesserungsplan und eigene Arbeit).
- Kein Lasttest.

## Risiken

- **Startzeit** vieler Spring-Dienste. Gegenmaßnahme: vorgebaute Images, Healthchecks, `depends_on: condition: service_healthy`.
- **Kein zweiter Pfad:** Pontix ist entfernt (ADR-002, revidiert 12.12.2026); ACTOR ist der einzige Umsetzungspfad.
