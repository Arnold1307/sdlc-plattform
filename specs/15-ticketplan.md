# WS-15: Ticket-Plan im Vertrag

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1 · Abhängigkeiten: WS-01 (abgeschlossen) · Blockiert einen ehrlichen Golden Path (WS-05)

## Problem

SpecLab erzeugt einen Ticket-Plan und hängt ihn als `### Ticket-Plan (SpecLab-Snapshot)` unter `## Hintergrund`. Der Renderer schreibt dazu den Satz, dass der factory-spec/v1-Importer diesen Abschnitt nicht übernimmt (`FactorySpecMarkdownRenderer`).

`factory-spec/v1` ignoriert weitere `## `-Abschnitte (`sdlc-contracts/docs/factory-spec-v1.md`, Abschnitt 1.2). ACTOR legt beim Import genau eine Aufgabe an und setzt die Zahl der Subtasks fest auf 0 (`FactorySpecImportService`, Kommentar „Ticket-Plan gehört nicht zu factory-spec/v1“).

Die ACTOR-TODO markiert die Übernahme als erledigt. Der Code tut das Gegenteil. SpecLab-TODO lässt offen, ob der Plan ankommt. Wer eine freigegebene Spec übergibt, sieht Arbeitspakete in SpecLab und eine einzelne Karte in ACTOR.

## Ziel

Der Ticket-Plan ist ein optionaler, geprüfter Abschnitt derselben Datei. ACTOR legt daraus Kind-Aufgaben an. Importer, die den Abschnitt nicht kennen, bleiben für Ziel, Nicht-Ziele und Akzeptanzkriterien konform. Die Formatkennung bleibt `factory-spec/v1`.

## Soll-Abschnitt

Unter den Pflichtabschnitten, nicht im Hintergrund:

```
## Ticket-Plan

### TP-1

- **Titel** Reset-Link senden
- **Requirement** REQ-1
- **Aktion** create
- **Szenarien** AK-1, AK-2
- **Blockiert durch** 
- **Ticket** 
```

Regeln:

- `### TP-<n>` ist eindeutig in der Datei. `<n>` ist eine Ziffernfolge.
- `Titel`, `Requirement` und `Aktion` sind Pflicht und nicht leer. `Aktion` ist `create` oder `link`.
- `Szenarien` verweist nur auf `AK-<n>`, die in derselben Datei stehen.
- `Blockiert durch` verweist nur auf andere `TP-<n>` derselben Datei. Zyklen sind ein Fehler.
- `Ticket` ist leer oder ein vorhandener Schlüssel.
- Fehlt `## Ticket-Plan`, ist der Plan leer. Ein leerer Abschnitt ist ein leerer Plan, kein Fehler.
- Der Snapshot unter `## Hintergrund` entfällt. Hintergrund bleibt Freitext.

## Anforderungen

- **A-1 Norm.** `sdlc-contracts/docs/factory-spec-v1.md` beschreibt den Abschnitt. Neue Fixtures: gültiger Plan, leerer Plan, unbekannte AK-Referenz, Zyklus. Alte gültige Fixtures ohne den Abschnitt bleiben gültig.
- **A-2 Bibliotheken.** Java- und Python-Parser liefern die Positionen in Dateireihenfolge. Ungültige Pläne liefern den Fehlercode `TICKET_PLAN_INVALID` und kein Teilmodell.
- **A-3 SpecLab.** Der Export schreibt `## Ticket-Plan` aus `TicketPlanService`. Der Hinweis, der Importer übernehme den Plan nicht, entfällt. Die Prüfsumme deckt den neuen Abschnitt.
- **A-4 ACTOR.** `POST /api/v1/work/specs/import` erzeugt die Eltern-Aufgabe wie heute und je Position eine Kind-Aufgabe mit `parent_id`, Titel, Requirement-Key, Szenario-Verweis und Blockier-Kanten. Ein zweiter Import derselben Prüfsumme legt keine zweiten Kinder an (bestehende Receipt-Idempotenz).
- **A-5 Andere Importer.** ai-learning darf den Abschnitt ignorieren. Seine Vertragstests für Ziel und Akzeptanzkriterien bleiben grün.
- **A-6 TODO-Stand.** Die ACTOR-TODO wird erst abgehakt, wenn AK-2 grün ist. Bis dahin ist der vorhandene Haken falsch und wird zurückgesetzt.

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine freigegebene Spec mit zwei Planpositionen, die zweite blockiert durch die erste
- **Wenn** SpecLab exportiert und der Vertragstest die Datei liest
- **Dann** stehen beide Positionen unter `## Ticket-Plan` und nicht unter `## Hintergrund`

### AK-2
- **Gegeben** diese Datei
- **Wenn** ACTOR sie importiert
- **Dann** gibt es eine Eltern-Aufgabe und zwei Kind-Aufgaben, die zweite verweist auf die erste, und die Empfangsbestätigung ist `accepted`

### AK-3
- **Gegeben** dieselbe Prüfsumme wird erneut importiert
- **Wenn** der zweite Aufruf zurückkommt
- **Dann** ist der Status `duplicate` und die Zahl der Kind-Aufgaben bleibt zwei

### AK-4
- **Gegeben** ein Plan, der `AK-9` nennt, obwohl die Datei nur `AK-1` enthält
- **Wenn** der Parser läuft
- **Dann** ist das Ergebnis `TICKET_PLAN_INVALID` und ACTOR legt keine Aufgabe an

### AK-5
- **Gegeben** eine v1.0.0-Fixture ohne Ticket-Plan
- **Wenn** Java- und Python-Parser sie lesen
- **Dann** ist der Plan leer und Ziel sowie Akzeptanzkriterien sind unverändert

## Nicht-Ziele

- Keine Jira-Anlage. `Aktion: link` speichert nur den Schlüssel.
- Keine Schätzungen und keine Velocity. Die stehen in ACTOR, nicht im Vertrag.
- Kein neues Format `factory-spec/v2`.

## Risiken

- **Prüfsummen vorhandener Exporte ändern sich**, sobald SpecLab den Abschnitt schreibt. Gegenmaßnahme: nur neue Exporte nutzen den Abschnitt; bereits übergebene Dateien bleiben gültig.
- **Zyklische Blocker.** Gegenmaßnahme: Fehlercode statt stiller Kante.
