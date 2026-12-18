# WS-07: Wirkungsmessung

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Tidemark aufgegangen; dort liegen README und Specs (`../../Tidemark/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-02 (Metriken), WS-05/WS-06 (Ereignisse)

## Problem

Die Projekte beschreiben Funktionen, aber keinen gemessenen Nutzen. Eine Qualitätsampel oder „belegte Befunde“ sagen nichts darüber, ob Reviews schneller werden, ob weniger Fehler in Produktion kommen oder ob sich die KI-Kosten lohnen. Ohne Ausgangswert lässt sich keine Verbesserung belegen – weder intern noch gegenüber Kunden.

## Ziel

Ein kleiner, fester Satz Kennzahlen wird automatisch aus den Ereignissen berechnet, gegen einen Ausgangswert verglichen und in einem Dashboard gezeigt.

## Kennzahlen

| Nr. | Kennzahl | Definition | Quelle |
|---|---|---|---|
| K-1 | Durchlaufzeit Spec | `spec.approved` → letzter `merge.approved` derselben Spec | ACTOR, SpecLab |
| K-2 | Review-Wartezeit | MR geöffnet → erste menschliche Review-Aktion | ACTOR / GitLab |
| K-3 | Annahmequote Befunde | akzeptierte / (akzeptierte + verworfene) Prüfstand-Befunde | `review.feedback` |
| K-4 | Falschalarmquote | verworfene Befunde mit Grund „falsch“ / alle Befunde | `review.feedback` |
| K-5 | Kriterien-Abdeckung | Anteil Akzeptanzkriterien mit Testbeleg beim Merge | WS-09 |
| K-6 | Nachgelagerte Fehler | Incidents/Bugs mit Verweis auf eine Spec innerhalb 30 Tagen nach Release | WS-10 |
| K-7 | KI-Kosten pro Spec | Summe `llm.run`-Kosten je `spec_ref` | Gateway |
| K-8 | Nachweis-Vollständigkeit | Anteil Releases ohne Lücken | WS-06 |
| K-9 | Nutzerzufriedenheit | Kurzumfrage (1–5) nach jedem Review in ACTOR, freiwillig | ACTOR |

## Anforderungen

- **A-1** Kennzahlen K-1 bis K-8 werden aus dem Ereignisspeicher (WS-06) berechnet und als Prometheus-Metriken bzw. als SQL-Sicht für Grafana bereitgestellt.
- **A-2** Ausgangswert: Für K-1, K-2, K-6 wird vor Einführung ein Zeitraum von mindestens 8 Wochen aus GitLab/Jira-Daten erhoben (Skript), für ein Pilotteam.
- **A-3** Dashboard „Wirkung“ in Grafana: Verlauf je Kennzahl, Ausgangswert als Linie, Filter nach Projekt und Team.
- **A-4** Keine Leistungsbewertung einzelner Personen: Kennzahlen nur ab Teamebene, mindestens 5 Personen je Aggregat. Abstimmung mit Betriebsrat vor Einführung.
- **A-5** Monatlicher Bericht (Markdown/PDF) automatisch aus dem Dashboard.
- **A-6** K-9 als optionale Rückfrage in ACTOR, höchstens einmal pro Tag und Person.

## Akzeptanzkriterien

### AK-1
- **Gegeben** zehn Golden-Path-Läufe mit unterschiedlichem Review-Feedback
- **Wenn** das Dashboard geöffnet wird
- **Dann** zeigt K-3 den exakt aus den Testdaten berechneten Wert

### AK-2
- **Gegeben** ein Team mit 3 Personen
- **Wenn** Kennzahlen nach Team gefiltert werden
- **Dann** zeigt das Dashboard „zu wenige Personen für Auswertung“ statt Werten

### AK-3
- **Gegeben** der Ausgangswert ist erhoben
- **Wenn** der Monatsbericht erstellt wird
- **Dann** enthält er für K-1, K-2, K-6 Ausgangswert, aktuellen Wert und Veränderung in Prozent

## Nicht-Ziele

- Keine Produktivitätsmessung pro Entwickler.
- Keine DORA-Metriken vollständig (Deployment-Frequenz etc.), solange es keinen einheitlichen Deploy-Prozess gibt (WS-12).

## Risiken

- **Kleine Fallzahlen** im Pilot. Gegenmaßnahme: Konfidenzintervalle anzeigen; Aussagen erst ab 30 Specs.
- **Mitbestimmung.** Ohne Betriebsratsfreigabe kein Rollout (A-4).
