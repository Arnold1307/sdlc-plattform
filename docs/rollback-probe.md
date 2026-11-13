# Rollback-Probe

WS-22 T7 (A-6). Pflicht pro Quartal und vor dem ersten Produktiv-Release, immer in `staging`.
Ein Protokoll je Probe; neueste Probe oben. Solange die Zielplattform offen ist, ist `staging` der lokale Compose-Stack und die Probe kein Produktionsnachweis.

Bestanden heißt: Die Version nach dem Rollback entspricht der Version vor der Probe, der Health-Check ist grün, und es gibt ein Ereignis `release.rolled_back`.

## Kopf

| Feld | Eintrag |
|---|---|
| Probe-Nr. | |
| Datum (JJJJ-MM-TT) | |
| Dienst | |
| Umgebung | staging |
| Durchgeführt von | |
| Anlass | Quartal / vor erstem Produktiv-Release |

## Versionen

| Feld | Eintrag |
|---|---|
| Version vorher (läuft vor der Probe, soll nach dem Rollback wieder laufen) | |
| Geprobte Version (wird ausgerollt und zurückgenommen) | |
| Version nachher (läuft nach dem Rollback) | |
| Image-Digest nachher | |

## Dauer

| Feld | Eintrag |
|---|---|
| Start (UTC) | |
| Ende (UTC) | |
| Dauer bis grüner Health-Check (Minuten) | |
| Zielwert für die Dauer | festzulegen |

## Ergebnis

- [ ] bestanden
- [ ] nicht bestanden

Begründung (bei nicht bestanden: welcher Schritt, welche Fehlermeldung):

## Ereignis und Nachweis

| Feld | Eintrag |
|---|---|
| Ereignis `release.rolled_back` (ID oder Link in company-mcp) | |
| Health-Check-Nachweis (Link oder Ausgabe) | |
| Workflow-Lauf (Link) | |

## Abweichungen

Jede Abweichung vom dokumentierten Ablauf eintragen, auch wenn sie das Ergebnis nicht verändert hat.

| # | Abweichung | Auswirkung | Maßnahme | Verantwortlich | Frist |
|---|---|---|---|---|---|
| 1 | | | | | |
