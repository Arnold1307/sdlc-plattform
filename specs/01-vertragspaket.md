# WS-01: Gemeinsames Vertragspaket `sdlc-contracts`

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1 · Abhängigkeiten: keine

## Problem

Das Übergabeformat `factory-spec/v1` ist in **fünf Projekten getrennt implementiert**, ohne gemeinsames Schema:

| Projekt | Datei | Abweichung (Stand 08.11.2026) |
|---|---|---|
| SpecLab (Erzeuger) | `spec/application/FactorySpecMarkdownRenderer.java` | Referenz: Prüfsumme `sha256:<hex>` über den Körper nach dem Frontmatter, `state: approved`, Kriterien `### AK-n` mit Gegeben/Wenn/Dann |
| ACTOR | `work/spec/FactorySpecParser.java` | **Fehlt die Prüfsumme, berechnet ACTOR sie selbst** – ungeprüfte Specs werden angenommen. Akzeptiert die Felder `sha256` und `hash` als Ersatz. `state` ist standardmäßig `draft`. Kriterien auch aus Aufzählungspunkten |
| ai-learning | `service/FactorySpecParser.java` | Prüft keine Prüfsumme; akzeptiert Abschnittsnamen `non-goals`, `abgrenzung` |
| Pontix | `superpowers/FactorySpecValidator.java` | Eigener Prüfer, von SpecLab optional aufgerufen |
| Pipeline | `src/pruefstand/spec.py` | Markdown **und** ein JSON-Format mit anderen Feldnamen (`spec_version`, `ticket_id`, `intent`, `acceptance_criteria[].critical`) |

Dazu kommen Übergaben ohne gemeinsamen Umschlag: ACTOR (`/api/v1/work/agent-handoff`, `/review-feedback`), Pipeline (`schema/agent-handoff.schema.json`, `review-feedback.schema.json`, `report.schema.json`), KANON-Sync, Kostenmeldung an company-mcp. Keine Übergabe hat eine Empfangsbestätigung mit festem Format.

## Ziel

Ein Repo `C:\Develop\SDLC\sdlc-contracts` ist die einzige Quelle für Formate zwischen den Systemen. Es liefert Schemas, Beispieldateien und je eine Bibliothek für Java und Python. Alle fünf Spec-Leser verwenden die Bibliothek.

## Anforderungen

- **A-1 Formatbeschreibung.** `docs/factory-spec-v1.md` beschreibt das Markdown-Format normativ: Frontmatter-Felder `format`, `ref`, `title`, `version`, `state`, `checksum`; Pflichtabschnitte `## Ziel`, `## Akzeptanzkriterien`; optional `## Nicht-Ziele`, `## Hintergrund`; Kriterien als `### AK-<n>` mit den Zeilen `- **Gegeben** …`, `- **Wenn** …`, `- **Dann** …` und optional `- **Kritisch** ja` (fehlt die Zeile, ist das Kriterium nicht kritisch). Die Zeile `Kritisch` ist eine abwärtskompatible Ergänzung: SpecLab erzeugt sie heute nicht, Pipeline kennt `critical` bisher nur aus dem JSON-Format.
- **A-2 Prüfsumme.** `checksum` hat die Form `sha256:<64 Kleinbuchstaben-Hex>`. Eingabe ist der UTF-8-Text **nach** der Zeile `---`, die das Frontmatter schließt, nach Umwandlung von `\r\n` und `\r` in `\n`. Das entspricht SpecLab heute.
- **A-3 Kanonisches Modell.** `schemas/factory-spec-v1.schema.json` (JSON Schema 2020-12) beschreibt das geparste Ergebnis: `format`, `ref`, `title`, `version` (Ganzzahl ≥ 1), `state` (`draft`|`approved`), `checksum`, `goal`, `non_goals[]`, `acceptance_criteria[]` (`id`, `given`, `when`, `then`, `critical`), `background` (Markdown oder `null`).
- **A-4 Strenger Parser.** Fehlende oder falsche Prüfsumme, ein anderes `format`, fehlendes Ziel, keine Kriterien, doppelte Kriterien-IDs und unvollständige Kriterien sind Fehler mit festem Fehlercode. Ersatzfelder (`sha256`, `hash`) und Aufzählungspunkte als Kriterien gibt es nicht.
- **A-5 Fehlercodes.** `MISSING_FRONTMATTER`, `UNSUPPORTED_FORMAT`, `MISSING_FIELD`, `MISSING_CHECKSUM`, `MALFORMED_CHECKSUM`, `CHECKSUM_MISMATCH`, `MISSING_GOAL`, `MISSING_CRITERIA`, `DUPLICATE_CRITERION`, `INCOMPLETE_CRITERION`, `TOO_LARGE`, `NOT_APPROVED` (nur aus `requireApproved()`). Grenze: 200 000 Byte (wie Pipeline heute).
- **A-6 Freigabe ist Sache des Empfängers.** Der Parser liest `draft` und `approved`. `requireApproved()` lehnt `draft` mit `NOT_APPROVED` ab; Importe in ACTOR, Pipeline und ai-learning rufen es auf.
- **A-7 Konformitätsdateien.** `fixtures/factory-spec/valid/*.md` mit `*.expected.json` und `fixtures/factory-spec/invalid/*.md` mit `*.error` (ein Fehlercode). Java- und Python-Tests laufen über **dieselben** Dateien.
- **A-8 Ereignis-Umschlag.** `schemas/sdlc-event-v1.schema.json`: `event_id` (UUID), `event_type` (z. B. `spec.approved`, `task.handoff`, `review.completed`, `review.feedback`, `wiki.updated`, `llm.run`, `release.deployed`), `occurred_at`, `trace_id` (32 Hex, W3C), `source` (`system`, `instance`), `spec_ref` (`ref`, `version`, `checksum`, optional), `payload` (Objekt).
- **A-9 Empfangsbestätigung.** `schemas/sdlc-receipt-v1.schema.json`: `event_id`, `receiver`, `status` (`accepted`|`duplicate`|`rejected`), `reason` (Pflicht bei `rejected`), `received_at`. Empfänger behandeln `event_id` idempotent: zweite Zustellung ergibt `duplicate` ohne Nebenwirkung.
- **A-10 Bestehende Schemas.** Die drei Schemas aus `Pipeline/schema/` ziehen nach `sdlc-contracts/schemas/` um; Pipeline liest sie aus dem Paket.
- **A-11 Verteilung.** Java: `de.sdlc:sdlc-contracts` (Java 21, keine Laufzeitabhängigkeit außer JDK). Python: `sdlc-contracts` (Python ≥ 3.12, nur Standardbibliothek). Version 1.0.0, SemVer; inkompatible Änderung am Format heißt `factory-spec/v2`, nicht neue Paket-Hauptversion allein.

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine von SpecLab exportierte Spec
- **Wenn** Java- und Python-Parser sie lesen
- **Dann** liefern beide dasselbe kanonische JSON, das gegen `factory-spec-v1.schema.json` gültig ist

### AK-2
- **Gegeben** eine Spec, deren Körper nach dem Export um ein Zeichen geändert wurde
- **Wenn** ein Parser sie liest
- **Dann** scheitert er mit `CHECKSUM_MISMATCH`

### AK-3
- **Gegeben** eine Spec ohne `checksum`
- **Wenn** sie an `POST /api/v1/work/specs/import` in ACTOR geht
- **Dann** antwortet ACTOR mit 400 und Fehlercode `MISSING_CHECKSUM` und legt nichts an

### AK-4
- **Gegeben** alle Dateien unter `fixtures/factory-spec/`
- **Wenn** die Testsuiten von SpecLab, ACTOR, ai-learning und Pipeline laufen
- **Dann** bestehen alle Konformitätstests

### AK-5
- **Gegeben** ein Ereignis mit bekannter `event_id`
- **Wenn** es ein zweites Mal zugestellt wird
- **Dann** antwortet der Empfänger mit `status: duplicate` und ändert keine Daten

## Nicht-Ziele

- Kein Code-Generator für Typen aus Schemas (die Bibliothek ist handgeschrieben und klein).
- Kein Nachrichtenbroker. Übergaben bleiben HTTP; der Umschlag macht sie nachvollziehbar.
- Keine Migration alter Specs ohne Prüfsumme. Wer welche hat, exportiert neu aus SpecLab.

## Risiken

- **Strenger Parser bricht Bestandsimporte** in ACTOR und ai-learning. Gegenmaßnahme: Umstellung pro Repo mit Konformitätstests; Abweichungen im CHANGELOG nennen.
- **Pipeline-JSON-Format hat Nutzer.** Es bleibt ein Jahr lesbar, wird aber über eine Abbildungsfunktion in das kanonische Modell übersetzt und als veraltet gemeldet.
