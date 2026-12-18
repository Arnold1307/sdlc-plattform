# WS-20: Architektur- und Design-Stufe

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Keystone aufgegangen; dort liegen README und Specs (`../../Keystone/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-01 (Vertrag), WS-05 (Golden Path), WS-06 (Nachweis) · Führend: SpecLab (ADR-002 bleibt unverändert)

## Problem

Zwischen der freigegebenen Spec (Gate 1) und der Umsetzung gibt es keine Stelle, an der technische Entscheidungen, Risiken und Sicherheitsannahmen festgehalten und geprüft werden. ACTOR hat einen Architect-Agenten mit ADR-Export, aber die Entscheidungen bleiben im jeweiligen Umsetzungssystem. Ein Reviewer oder Auditor kann heute nicht beantworten: „Welche Architekturentscheidung lag dieser Änderung zugrunde, und wer hat das Sicherheitsrisiko akzeptiert?“ Der Prüfstand prüft gegen Spec und Regeln, aber nicht gegen getroffene Entscheidungen.

## Ziel

Jede Spec, die Architektur, Schnittstellen oder Sicherheit berührt, trägt einen geprüften Design-Abschnitt mit verlinkten ADRs und einem kurzen Bedrohungsmodell. Die Entscheidungen sind projektübergreifend auffindbar und fließen in den Nachweis pro Release.

## Anforderungen

- **A-1 Design-Abschnitt im Vertrag.** `factory-spec/v1` bekommt einen optionalen Abschnitt `## Design` mit Unterpunkten `ADRs` (Liste von IDs `ADR-<projekt>-<nr>`), `Schnittstellen` (betroffene Verträge/Endpunkte) und `Risiken`. Änderung ist additiv (Minor-Version von `sdlc-contracts`), alte Specs bleiben gültig.
- **A-2 Bedrohungsmodell light.** Unter `Risiken` steht pro betroffenem Datenfluss eine Zeile nach STRIDE (Kategorie, Annahme, Gegenmaßnahme, akzeptiert von). Pflicht, wenn ein Akzeptanzkriterium als kritisch markiert ist oder die Datenklasse `vertraulich` oder höher berührt wird.
- **A-3 Design-Review in SpecLab.** Neue optionale Workflow-Stufe `design-review` zwischen Gate 1 und Übergabe (Vorlage `security-review` erweitern, kein neues Gate-System). Freigebende Rolle: DEV-Lead oder Architekt.
- **A-4 ADR-Register.** Jedes Repo führt ADRs unter `docs/adr/` im Format von `sdlc-plattform/adr/`. `sdlc-plattform` erzeugt per Skript ein Register (`adr/REGISTER.md`) über alle Repos: ID, Titel, Status, Datum, betroffene Specs.
- **A-5 Prüfung im Prüfstand.** Prüfstand meldet einen Hinweis, wenn eine Spec im Design-Abschnitt ADRs nennt, die im Register fehlen oder den Status `abgelöst` haben.
- **A-6 Nachweis.** Der Nachweis (WS-06) übernimmt pro Spec die ADR-IDs und die akzeptierten Risiken samt Person. Fehlt ein Pflicht-Bedrohungsmodell (A-2), entsteht eine Lücke `THREAT_MODEL_MISSING`.

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine Spec mit kritischem Akzeptanzkriterium ohne Abschnitt `Risiken`
- **Wenn** sie zur Freigabe eingereicht wird
- **Dann** zeigt SpecLab einen Qualitätsbefund „Bedrohungsmodell fehlt“ und verlangt eine Begründung
- **Kritisch** ja

### AK-2
- **Gegeben** eine exportierte Spec mit `## Design` und zwei ADR-IDs
- **Wenn** ACTOR, Pipeline und ai-learning sie parsen
- **Dann** lesen alle Konsumenten den Abschnitt ohne Fehler, und Specs ohne den Abschnitt bleiben gültig

### AK-3
- **Gegeben** ein ADR mit Status `abgelöst`, auf das eine Spec verweist
- **Wenn** der Prüfstand die zugehörige Änderung prüft
- **Dann** erscheint ein Hinweis mit ADR-ID und Nachfolger

### AK-4
- **Gegeben** ein Release mit einer Spec, deren Pflicht-Bedrohungsmodell fehlt
- **Wenn** der Nachweis gebaut wird
- **Dann** steht er auf „mit Lücken“ und nennt `THREAT_MODEL_MISSING` für diese Spec

## Nicht-Ziele

- Kein eigenes Architektur-Werkzeug und kein Modellierungseditor.
- Keine vollständige Threat-Modeling-Methodik (kein Ersatz für ein Security-Review bei hohem Risiko).

## Risiken

- **Formularmüdigkeit:** Pflicht nur bei kritischen Kriterien oder sensiblen Daten, sonst optional.
- **Vertragsänderung:** Additive Minor-Version; Konformitätsfixtures in `sdlc-contracts` zuerst erweitern.
