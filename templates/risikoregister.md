# Risikoregister SDLC-Kette

Stand: 2026-11-13 · Status: Vorlage · Quelle für Vorbefüllung: `PROJEKTUEBERSICHT.md` Abschnitt 7.1a

Dieses Register hält Risiken der SDLC-Kette fest, die nicht sofort behoben werden. Jede Zeile hat genau eine freigebende Entscheidung. Eine Zeile ohne Verantwortliche oder ohne Akzeptanz ist offen, nicht akzeptiert.

---

## Begriffe

| Feld | Bedeutung |
|---|---|
| **Auswirkung** | `gering` (Nacharbeit in einem Repo), `mittel` (Nachweis oder Release betroffen), `hoch` (Sicherheit, Datenschutz oder Audit betroffen) |
| **Eintrittswahrscheinlichkeit** | `niedrig` (unwahrscheinlich in 12 Monaten), `mittel` (unter bekannten Bedingungen), `hoch` (tritt ohne Gegenmaßnahme auf oder ist bereits belegt) |
| **Verantwortlich** | Rolle (z. B. Owner eines Repos, PO, Datenschutzverantwortlicher) oder `zu benennen`. Keine Personennamen in diesem Register. |
| **Akzeptanz** | Datum und Entscheidung der freigebenden Rolle, z. B. `2026-12-01, akzeptiert mit Auflage: Stichprobe im Quartal`. Nur die freigebende Rolle trägt ein. Der Verfasser der Zeile trägt keine Akzeptanz ein. |
| **Verweis** | Spec (`specs/NN-…md`), ADR oder die Nachweis-Lücke, die das Risiko belegt |

---

## Register

| ID | Beschreibung | Auswirkung | Eintrittswahrscheinlichkeit | Maßnahme | Restrisiko | Verantwortlich | Akzeptanz (Datum, Entscheidung) | Verweis (Spec / Nachweis-Lücke) |
|---|---|---|---|---|---|---|---|---|
| R-001 | **Vorschlag.** Rolle `AUDITOR` fehlt im Java-Enum `iam.Role`. Eine Bindung mit diesem Wert scheitert beim Laden. Der Nachweis-Lesezugriff nutzt bisher nur eine Konstante. | hoch: Prüfer kann Nachweise nicht über eine reguläre Rollenbindung lesen | hoch: tritt bei jeder Bindung auf | Rolle im Enum ergänzen, Test mit Bindung `AUDITOR`. Änderung in `iam` vorab freigeben lassen. | niedrig nach Umsetzung | zu benennen (Owner company-mcp) | offen | WS-06 T6/T7, WS-04 A-2; `EvidenceAccess` |
| R-002 | **Vorschlag.** Zuordnung Release → Ereignisse hat keinen Vertrag. `release_id`, `commit_from`, `commit_to`, `tasks` im Payload von `release.deployed` sind nur Konvention. | mittel: Nachweis kann Commits nicht sicher einem Release zuordnen | mittel | Payload-Schema in `sdlc-contracts` aufnehmen, Fixtures und Konsumenten angleichen | mittel, solange Schema vorläufig ist | zu benennen (Owner sdlc-contracts) | offen | WS-01, WS-06 T2, WS-22 T4/T5 |
| R-003 | **Vorschlag.** Outbox: `due()` sperrt keine Zeilen. Bei parallelen Relays ist Doppelzustellung möglich, `FOR UPDATE SKIP LOCKED` fehlt. | mittel: Ereignisse doppelt verarbeitet; ohne Idempotenz beim Empfänger falsche Nachweise | mittel: nur bei parallelen Relays | `FOR UPDATE SKIP LOCKED` einbauen, Idempotenz-Test je Empfänger über `event_id` | niedrig | zu benennen (Owner company-mcp) | offen | WS-06 T3 |
| R-004 | **Vorschlag.** Lücke im Nachweis-Bau: automatischer Bau bei `release.deployed` (A-3) ist nicht umgesetzt, heute nur manuell über `:build`. `previous_hash` gilt nur innerhalb eines Release. | hoch: Nachweise entstehen nicht zuverlässig pro Release, Hash-Kette endet an der Release-Grenze | hoch: ohne Absender gibt es keinen Auslöser | Auslöser und Hash-Kette über Releases entscheiden, Entscheidung als ADR oder Spec-Änderung festhalten | mittel | zu benennen (Owner company-mcp) | offen | WS-06 A-3, WS-22 |
| R-005 | **Vorschlag.** Ungeprüfte CI-Teile: jq-Filter in den Workflows, Action-Versionen in `security.yml` (Tags statt SHA, nicht geprüft), `POST /api/v1/events` im Golden Path nicht belegt. | hoch: Sicherheitsschranke könnte still wirkungslos sein, Golden-Path-Nachweis bleibt unbelegt | mittel | ersten echten CI-Lauf ausführen, Action-Versionen prüfen und auf SHA pinnen | mittel bis zum ersten grünen Lauf | zu benennen (Owner sdlc-plattform) | offen | WS-12 A-5, WS-21 A-4; `.github/workflows/security.yml` |

> Die Zeilen R-001 bis R-005 sind Vorschläge aus `PROJEKTUEBERSICHT.md` 7.1a. Sie sind nicht bewertet und nicht akzeptiert. Die Verantwortlichen und Akzeptanzen legt die Projektleitung fest.

---

## Beispiel (nur zur Illustration)

> **BEISPIEL, nicht übernehmen.** Die Zeile zeigt das Ausfüllmuster. Der Sachverhalt ist erfunden.

| ID | Beschreibung | Auswirkung | Eintrittswahrscheinlichkeit | Maßnahme | Restrisiko | Verantwortlich | Akzeptanz (Datum, Entscheidung) | Verweis (Spec / Nachweis-Lücke) |
|---|---|---|---|---|---|---|---|---|
| R-000 (BEISPIEL) | Ein Dienst-Token erscheint in einem Log-Auszug. | hoch | niedrig | Token rotieren, Log-Maskierung prüfen | niedrig | Rolle: Owner des Dienstes | 2026-12-01, akzeptiert mit Auflage: Maskierung bis 2026-12-15 | WS-04 A-6 |

---

## Pflegeregeln

1. Eine Zeile je Risiko. Neue Risiken bekommen die nächste freie ID (`R-006` ff.).
2. Nach jeder Maßnahme das Restrisiko neu bewerten. Wer schließt, trägt das Datum ein.
3. Ein Risiko mit Auswirkung `hoch` und ohne Akzeptanz blockiert den Release-Schritt, der darauf aufbaut. Diese Regel gilt, sobald WS-22 Gate 3 bindet.
4. Keine Personennamen, keine Tokens, keine Mail-Adressen im Register.
