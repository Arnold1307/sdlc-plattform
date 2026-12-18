# WS-06: Nachweis pro Release (USP)

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-01, WS-02, WS-03 (Ledger), WS-05 (Ereignisse aus dem Ablauf) · Entscheidung E4 (Ort: company-mcp)

## Problem

Die Bausteine für Nachweisbarkeit sind verstreut: Prüfsummen in SpecLab, hashverkettetes Audit-Log in SpecLab (`audit`-Modul), Befunde mit Belegen in Prüfstand, Review-Feedback in ACTOR, Run-Ledger und Kosten in company-mcp. Niemand kann heute auf die Frage „Welche Anforderung, welche Prüfung, welches Modell und wer hat freigegeben – für diese Änderung im Release 2.3?“ eine Antwort in einem Dokument geben. Genau diese Frage stellen Audits nach EU AI Act, DORA, NIS2 und interne Revision.

## Ziel

Zu jedem Release entsteht automatisch ein **Nachweis** (`sdlc-evidence/v1`, JSON + lesbares HTML/PDF), der jede enthaltene Änderung lückenlos bis zur freigegebenen Anforderung zurückverfolgt und manipulationssicher ist.

## Inhalt eines Nachweises

Pro Release:
- Release-Kennung, Zeitpunkt, Umgebung, Commit-Bereich, Ersteller des Nachweises.
- Pro enthaltener Spec: `ref`, `version`, `checksum`, Freigebende (Gate 1) mit Zeitpunkt, Akzeptanzkriterien.
- Pro Aufgabe/Merge Request: Aufgaben-ID in ACTOR, Commits, Prüfstand-Bericht (Hash, Anzahl Befunde je Schwere, Spec-Abdeckung je Kriterium aus WS-09), Review-Feedback (akzeptiert/verworfen, von wem), menschliche Freigabe des Merges.
- KI-Beteiligung: alle `llm.run` mit dieser `spec_ref`/`task_ref`: Dienst, Modell und Version, Datenklasse, Kosten, Zeitpunkt. Summe der Kosten pro Spec.
- Wissen: aktualisierte company-brain-Seiten mit Revision.
- **Lücken**: jede fehlende Station wird ausdrücklich als Lücke aufgeführt (z. B. „AK-3 ohne Testbeleg“, „Merge ohne Prüfstand-Bericht“). Ein Nachweis verschweigt nichts.
- Integrität: SHA-256 über das kanonische JSON; Verkettung mit dem Hash des vorigen Release-Nachweises; optional Signatur (Sigstore/cosign oder Firmenzertifikat).

## Anforderungen

- **A-1 Ereignisspeicher.** company-mcp nimmt `sdlc-event/v1`-Ereignisse aller Typen an (`POST /api/v1/events`, App-Rolle `events.write`), speichert sie unveränderlich und idempotent nach `event_id`, indiziert nach `spec_ref`, `task_ref`, `trace_id`.
- **A-2 Absender.** SpecLab (`spec.approved`), ACTOR (`task.created`, `task.done`, `review.feedback`, `merge.approved`), Prüfstand (`review.completed`), company-brain (`wiki.updated`), Gateway (`llm.run`), CI/Deploy (`release.deployed`) senden Ereignisse. Senden ist „mindestens einmal“ mit lokalem Ausgangspuffer (Outbox-Tabelle in Java-Diensten).
- **A-3 Zusammenbau.** Bei `release.deployed` (Nutzlast: Release-Kennung, Commit-Bereich, enthaltene MR/Tasks) baut company-mcp den Nachweis aus den gespeicherten Ereignissen. Auch manuell: `POST /api/v1/evidence/releases/{releaseId}:build`.
- **A-4 Formate.** `GET /api/v1/evidence/releases/{releaseId}` liefert JSON (`sdlc-evidence/v1`, Schema in `sdlc-contracts`), `…/{releaseId}.html` eine lesbare Seite, `…/{releaseId}.pdf` für die Ablage.
- **A-5 Unveränderlich.** Ein erzeugter Nachweis wird nie überschrieben. Neuer Bau erzeugt eine neue Revision mit Verweis auf die alte.
- **A-6 Prüfbar.** `sdlc-evidence verify <datei>` (CLI im Python-Paket aus WS-01) prüft Hash, Kette und – soweit erreichbar – die Spec-Prüfsummen gegen SpecLab.
- **A-7 Rechte.** Lesen: Rolle `AUDITOR` und Projektmitglieder. Keine Prompt-Texte und keine Quellcodeinhalte im Nachweis, nur Hashes und Metadaten.
- **A-8 Oberfläche.** In company-mcp eine Seite „Nachweise“: Liste je Projekt, Ampel (vollständig / mit Lücken), Download.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein abgeschlossener Golden-Path-Lauf mit Ereignis `release.deployed`
- **Wenn** der Nachweis abgerufen wird
- **Dann** enthält er die Demo-Spec mit Freigebendem, alle drei Kriterien, den Prüfstand-Bericht, das Review-Feedback, mindestens einen `llm.run` mit Kosten und die company-brain-Seite

### AK-2
- **Gegeben** ein Release mit einem Merge ohne Prüfstand-Bericht
- **Wenn** der Nachweis gebaut wird
- **Dann** steht er auf „mit Lücken“ und nennt den Merge mit dem Grund „kein Prüfstand-Bericht“

### AK-3
- **Gegeben** ein Nachweis als JSON-Datei
- **Wenn** ein Feld nachträglich geändert und `sdlc-evidence verify` aufgerufen wird
- **Dann** meldet die Prüfung `HASH_MISMATCH` mit Exit-Code ≠ 0

### AK-4
- **Gegeben** dasselbe Ereignis wird zweimal gesendet
- **Wenn** der Nachweis gebaut wird
- **Dann** erscheint es genau einmal

## Nicht-Ziele

- Keine rechtliche Bewertung (kein „konform mit AI Act“-Stempel). Der Nachweis liefert Belege, die Bewertung macht der Mensch.
- Kein Ersatz für das Audit-Log der einzelnen Systeme.

## Risiken

- **Unvollständige Ereignisse** in der Anfangszeit erzeugen viele Lücken. Das ist gewollt sichtbar; die Lückenliste ist gleichzeitig die Aufgabenliste für Integration.
- **Datenmenge** `llm.run`. Gegenmaßnahme: Aufbewahrung 24 Monate, danach Verdichtung pro Spec.
