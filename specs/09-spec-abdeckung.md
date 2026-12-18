# WS-09: Spec-Abdeckung im Prüfstand

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-01 (`critical` im Markdown-Format)

## Ausgangslage

Prüfstand hat bereits `src/pruefstand/spec_coverage.py`: Es sucht in **geänderten** Testdateien nach Kriterien-IDs (flexibel `AK-1`, `ak_1`, `AK1`) und meldet je Kriterium „belegt“ oder „nicht belegt“. Kritische Kriterien ohne Beleg erzeugen Befunde.

Lücken:
1. SpecLab-Markdown kennt keine kritischen Kriterien → aus echten Specs entstehen nie Befunde (`parse_markdown_spec`: „every criterion is non-critical“).
2. Nur geänderte Testdateien zählen. Ein Kriterium, das schon durch einen bestehenden Test belegt ist, gilt als „nicht belegt“.
3. Ein ID-Treffer in einem Kommentar zählt wie ein echter Test. Ob der Test läuft und grün ist, wird nicht geprüft.
4. Ergebnis erscheint nicht in ACTOR und nicht im Nachweis.

## Ziel

Für jede Änderung zeigt Prüfstand pro Akzeptanzkriterium, ob es einen **ausgeführten, grünen** Test gibt, der sich darauf bezieht – über das ganze Repo, nicht nur über den Diff.

## Anforderungen

- **A-1 Kritisch in SpecLab.** Szenarien bekommen das Feld „kritisch“ (Oberfläche + Datenbank); der Export schreibt `- **Kritisch** ja` (WS-01 A-1).
- **A-2 Verweis-Konventionen.** Anerkannt werden: JUnit `@Tag("AK-3")` oder `@DisplayName` mit `[AK-3]`; pytest `@pytest.mark.criterion("AK-3")`; Vitest/Playwright Testtitel mit `[AK-3]`. Kommentare zählen nur als „erwähnt“, nicht als „belegt“.
- **A-3 Ganzes Repo.** Prüfstand durchsucht alle Testquellen des Repos (Pfade konfigurierbar, Standard `**/src/test/**`, `tests/**`, `**/*.spec.ts`, `**/*.test.ts`).
- **A-4 Ausgeführt und grün.** Wenn Testergebnisse vorliegen (JUnit-XML via `--test-results`), gilt ein Kriterium nur als „belegt“, wenn mindestens ein verweisender Test in den Ergebnissen grün ist. Status: `belegt`, `nur_erwähnt`, `fehlgeschlagen`, `nicht_ausgeführt`, `nicht_belegt`.
- **A-5 Befunde.** Kritisches Kriterium mit Status ≠ `belegt` → Befund Schwere „hoch“. Nicht-kritisch ohne Beleg → Hinweis.
- **A-6 Bericht.** `report.schema.json` bekommt `criteria_coverage[]` (`id`, `status`, `critical`, `evidence[]` mit Datei, Testname). Schemaänderung ist additiv.
- **A-7 Anzeige.** ACTOR zeigt bei der Aufgabe eine Kriterientabelle; der Nachweis (WS-06) übernimmt sie.

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine Spec mit kritischem `AK-2` und ein bestehender, grüner JUnit-Test mit `@Tag("AK-2")`, der im Diff nicht geändert wurde
- **Wenn** Prüfstand die Änderung prüft
- **Dann** ist `AK-2` `belegt` und es gibt keinen Befund

### AK-2
- **Gegeben** `AK-3` wird nur in einem Kommentar erwähnt
- **Wenn** Prüfstand prüft
- **Dann** ist `AK-3` `nur_erwähnt`

### AK-3
- **Gegeben** kritisches `AK-1` mit verweisendem, aber fehlgeschlagenem Test in den JUnit-Ergebnissen
- **Wenn** Prüfstand prüft
- **Dann** ist `AK-1` `fehlgeschlagen` und es gibt einen Befund „hoch“

### AK-4
- **Gegeben** eine SpecLab-Spec mit einem als kritisch markierten Szenario
- **Wenn** sie exportiert und von Prüfstand gelesen wird
- **Dann** ist das Kriterium `critical: true`

## Nicht-Ziele

- Keine semantische Prüfung, ob der Test das Kriterium wirklich prüft (später: Modellbewertung als Hinweis, nicht als Beleg).
- Keine Code-Coverage (Zeilenabdeckung).
