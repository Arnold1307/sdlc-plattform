# WS-17: Freigabe der Eval-Exporte

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1 als Entscheidung, Phase 3 als Nutzung · Abhängigkeiten: keine · Blockiert die contextchat-Zeile in WS-11

## Problem

contextchat kann Fälle als `contextchat-eval/v1` exportieren. Die Auswahl ist persistent, die Kennungen sind pseudonym, und der Export redigiert gängige E-Mail-, Bearer- und API-Key-Muster. Schreiben und Export verlangen `ROLE_ADMIN`. Der Export verwendet den bei der Auswahl gespeicherten Text (`contextchat/TODO.md`).

Fachliche Freigabe und Datenschutzprüfung sind offen. WS-11 sieht mindestens 30 contextchat-Fälle mit erwarteter Quelle vor und legt reale Fälle in einen zugriffsbeschränkten Speicher. Solange niemand entschieden hat, welche Texte diesen Speicher verlassen dürfen, darf der Export nicht zur Trainings- oder Regressionsgrundlage werden.

Dieselbe Lücke gilt für den Prüfstand: zehn synthetische Smoke-Fälle, kein unabhängig gelabelter Holdout (`Pipeline/TODO.md`). WS-14 deckt den Offline-Replay ab. Diese Spec deckt die Freigabe realer Texte ab.

## Ziel

Ein schriftlicher Beschluss, welche Inhalte in einen Eval-Satz dürfen, wer ihn sehen darf und wann er gelöscht wird. Exporte ohne diesen Beschluss bleiben im Dienst und verlassen ihn nicht.

## Anforderungen

- **A-1 Beschluss.** `sdlc-plattform/adr/ADR-005-eval-daten.md` mit Kontext, Entscheidung, Folgen. Der Nutzer nimmt ihn an. Ohne Annahmen bleibt diese Spec Entwurf und es wird kein Fall kopiert.
- **A-2 Datenklassen.** Der Beschluss nennt je Quelle (contextchat, Prüfstand-Diff, SpecLab-Eingabe) die erlaubte Klasse: `synthetisch`, `intern-redigiert`, `gesperrt`. `personenbezogen` und unredigierte Kundeninhalte sind `gesperrt`.
- **A-3 Mindestredaktion.** Neben den vorhandenen Mustern entfernt der Export Telefonnummern, Namen aus einem konfigurierten Denylist-Feld und Ticket-Schlüssel, die der Beschluss nennt. Ein Treffer, den die Redaktion nicht ersetzen kann, wirft den Fall aus dem Export und zählt ihn als `withheld`.
- **A-4 Zweckbindung.** Die Exportdatei trägt `purpose: regression` und `retention_days`. Eine Nutzung als Modellanbieter-Training ist untersagt und steht so im ADR.
- **A-5 Ort.** Dateien mit Klasse `intern-redigiert` liegen nur im zugriffsbeschränkten Speicher aus WS-11 A-6. Das Git-Repo enthält die Klasse `synthetisch` und ein Manifest mit Fallzahl und Prüfsumme.
- **A-6 contextchat.** `POST /api/eval-cases/export` antwortet mit 409 `EVAL_EXPORT_NOT_APPROVED`, solange ADR-005 nicht angenommen ist. Nach der Annahme bleibt `ROLE_ADMIN` Pflicht, und die Antwort enthält die Zahl `withheld`.
- **A-7 Prüfstand.** Echte Diffs aus WS-14 T3 gelten erst nach demselben ADR als `intern-redigiert`. Bis dahin bleiben sie außerhalb des Repos und außerhalb von WS-11.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ADR-005 ist nicht angenommen
- **Wenn** ein Admin den contextchat-Export aufruft
- **Dann** ist der Status 409 `EVAL_EXPORT_NOT_APPROVED` und es liegt keine Datei im Speicher

### AK-2
- **Gegeben** ADR-005 erlaubt nur `intern-redigiert` und ein Fall enthält eine nicht ersetzbare Telefonnummer
- **Wenn** der Export läuft
- **Dann** fehlt dieser Fall in der Datei und `withheld` ist mindestens 1

### AK-3
- **Gegeben** ein angenommener Beschluss und ein redigierter Satz
- **Wenn** das Manifest geprüft wird
- **Dann** nennt es Zweck `regression`, Aufbewahrungstage und die Prüfsumme, und das Repo enthält keinen Fall der Klasse `intern-redigiert`

## Nicht-Ziele

- Kein Regressionslauf und keine Schwelle. Das ist WS-11.
- Keine Anzeige des Vergleichslogs im Browser. company-mcp lässt das bewusst weg, weil der Endpunkt das Dienst-Token braucht.
- Keine fachliche Bewertung, ob die Antworten gut sind. Diese Spec entscheidet nur, ob die Texte den Dienst verlassen dürfen.

## Risiken

- **Redaktion erzeugt falsche Sicherheit.** Gegenmaßnahme: `withheld` statt stiller Ersetzung, und eine Stichprobe durch den Datenschutzverantwortlichen steht als Folge im ADR.
- **Beschluss verzögert WS-11.** Das ist beabsichtigt. Synthetische Fälle (WS-14, SpecLab-Strukturtests) laufen ohne diese Spec weiter.
