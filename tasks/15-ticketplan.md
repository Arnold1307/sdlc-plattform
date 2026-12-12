# WS-15 Ticket-Plan – Aufgaben

Spec: `specs/15-ticketplan.md`. Zuerst der Vertrag und die Fixtures, dann SpecLab, dann ACTOR.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Abschnitt in der Formatbeschreibung und Fixtures (gültig, leer, fremde AK, Zyklus) | `sdlc-contracts/docs/factory-spec-v1.md`, `fixtures/factory-spec/` | Vertragstests rot, dann grün | A-1, AK-4, AK-5 | ✅ |
| T2 | Java- und Python-Parser liefern Positionen oder `TICKET_PLAN_INVALID` | `sdlc-contracts` | dieselben Fixtures | A-2 | ✅ |
| T3 | SpecLab-Export schreibt `## Ticket-Plan` und entfernt den Snapshot-Hinweis | `SpecLab` `FactorySpecMarkdownRenderer` | AK-1 | A-3, AK-1 | ✅ |
| T4 | ACTOR legt Kind-Aufgaben an und bleibt bei gleicher Prüfsumme idempotent | `ACTOR` `FactorySpecImportService` | AK-2, AK-3 | A-4 | ✅ |
| T5 | ai-learning-Vertragstests gegen die neuen Fixtures (Pontix-Teil entfällt, Pontix entfernt 12.12.2026) | ai-learning | AK-5 | A-5 |
| T6 | ACTOR-TODO-Haken zurücksetzen, bis T4 grün ist; danach setzen. SpecLab-TODO schließen | `ACTOR/TODO.md`, `SpecLab/TODO.md` | Review | A-6 | ✅ |
## Arbeitsstand 13.11.2026

- **T5 teilweise:** ai-learning prüft nun die gültige Ticket-Plan-Fixture auf erhaltene Positionen/Blockierbeziehungen und weist Zyklen mit `TICKET_PLAN_INVALID` ab. Pontix prüft zusätzlich die gültige Ticket-Plan-Fixture; die ungültigen Fixtures einschließlich Zyklus werden bereits parameterisiert geprüft. Beide Maven-Vertragsläufe sind noch nicht ausgeführt.