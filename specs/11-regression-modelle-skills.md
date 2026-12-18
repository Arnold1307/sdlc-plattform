# WS-11: Regression für Modelle und Skills

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 3 · Abhängigkeiten: WS-03 (Gateway, Ereignis `model.changed`), WS-08 (KANON als Skill-Quelle)

## Ausgangslage

Prüfstand hat ein Regressionsformat (`Pipeline/eval/regression/`: Manifest, Fälle als Diff, Bewertung nach `rule_id`, Kategorie, Schwere und Zeilenbereich; Befehle `pruefstand-regression-eval` und `pruefstand-regression-run`). Es enthält **noch keine echten, unabhängig bewerteten Fälle**. company-mcp hat ein Vergleichsprotokoll (V15), aber Regressionsläufe bei Modell- und Skill-Wechsel sind offen (`PROJEKTSTATUS.md`). Andere KI-Funktionen (Spec-Generierung in SpecLab, Quiz in ai-learning, Antworten in contextchat) haben keine Regressionsfälle.

## Ziel

Vor jedem Modellwechsel (Registry) und jeder Skill-Veröffentlichung (KANON) läuft automatisch ein fester Satz echter Fälle. Verschlechtert sich das Ergebnis über eine Schwelle, wird der Wechsel blockiert, bis ein Mensch ihn ausdrücklich freigibt.

## Anforderungen

- **A-1 Fallsammlungen** je KI-Funktion mit eigenem Bewerter:
  | Funktion | Fälle | Bewertung |
  |---|---|---|
  | Prüfstand-Review | ≥ 30 echte, doppelt bewertete MR-Diffs (Protokoll aus `eval/README.md`) | vorhandener Scorer: Präzision, Trefferquote |
  | SpecLab Spec-Generierung | ≥ 20 Eingaben mit Referenz-Spec | Strukturprüfung (gültiges `factory-spec/v1`, Kriterien vollständig) + Modellbewertung mit Rubrik, Stichprobe menschlich |
  | ai-learning Quiz | ≥ 20 Lerneinheiten | Antwort richtig laut Quelle; Modellbewertung + Stichprobe |
  | contextchat | ≥ 30 Fragen mit erwarteter Quelle | Quelle getroffen; Antwort belegt |
- **A-2 Gemeinsames Laufformat.** Ergebnis jedes Laufs: `sdlc-eval-run/v1` (Funktion, Fallsammlung-Version, Modell, Skill-/Prompt-Version, Kennzahlen, Kosten, Dauer). Schema in `sdlc-contracts`.
- **A-3 Auslöser.** Ereignis `model.changed` (WS-03) und `skill.publish_requested` (KANON) starten den Lauf der betroffenen Funktionen. Lauf nutzt das **neue** Modell bzw. den neuen Skill über einen Gateway-Vorschau-Alias, ohne die Produktion umzustellen.
- **A-4 Schwelle und Sperre.** Pro Funktion eine Schwelle (Standard: Hauptkennzahl darf um höchstens 3 Prozentpunkte fallen). Unterschritten → Registry-Änderung bzw. Veröffentlichung bleibt im Status „wartet auf Freigabe“; Freigabe mit Begründung durch Rolle `PLATFORM_ADMIN` bzw. `CURATOR`.
- **A-5 Kosten.** Ein Lauf nennt Kosten vorab (Schätzung) und darf ein konfigurierbares Limit (Standard 20 €) nicht überschreiten.
- **A-6 Ablage.** Fallsammlungen mit realen Daten liegen in einem zugriffsbeschränkten Speicher (nicht im Repo), wie in `eval/regression/README.md` gefordert.
- **A-7 Anzeige.** company-mcp zeigt den Vergleich alt/neu (vorhandenes Vergleichsprotokoll V15 erweitern).

## Akzeptanzkriterien

### AK-1
- **Gegeben** Alias `standard` soll auf ein Modell wechseln, das im Prüfstand-Lauf 5 Prozentpunkte Präzision verliert
- **Wenn** die Registry-Änderung gespeichert wird
- **Dann** bleibt sie im Status „wartet auf Freigabe“ und der alte Alias bleibt aktiv

### AK-2
- **Gegeben** ein neuer Skill erreicht die Schwelle
- **Wenn** der Kurator veröffentlicht
- **Dann** ist der Skill veröffentlicht und der Lauf im Vergleichsprotokoll verlinkt

### AK-3
- **Gegeben** die Kostenschätzung eines Laufs liegt über dem Limit
- **Wenn** der Lauf starten soll
- **Dann** startet er nicht und meldet „Kostenlimit überschritten“

## Nicht-Ziele

- Kein allgemeines Eval-Framework für beliebige Projekte.
- Keine vollautomatische Freigabe bei Verbesserung (Mensch bestätigt immer, nur ohne Begründungspflicht).

## Risiken

- **Echte Fälle fehlen** (Prüfstand: 0). Das Sammeln ist die eigentliche Arbeit (T1) und braucht Rechte an Quellcode und zwei Bewerter.
