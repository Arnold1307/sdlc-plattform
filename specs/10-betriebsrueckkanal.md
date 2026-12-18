# WS-10: Rückkanal aus dem Betrieb

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Phoenix (Quelle; der Empfänger in company-mcp ist gebaut) aufgegangen; dort liegen README und Specs (`../../Phoenix/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 3 · Abhängigkeiten: WS-01 (Ereignisse), WS-08 (ADR-001: KANON als Skill-Quelle)

## Problem

Der Kreislauf endet beim Go-live. Lehren aus Incidents fließen nicht zurück: Weder Prüfstand-Regeln noch Skills noch Lerninhalte noch Specs ändern sich, wenn in Produktion etwas schiefgeht. In company-skill-path steht „Incident-Lehren aus Flightdeck als Regelvorschlag“ offen; Flightdeck liegt nicht im Workspace. Ein Incident- und On-Call-Prozess fehlt laut `PROJEKTSTATUS.md` ganz.

## Ziel

Ein abgeschlossener Incident mit Nachbetrachtung erzeugt automatisch Vorschläge an drei Stellen – immer zur menschlichen Freigabe:
1. Regelvorschlag für Prüfstand (über company-skill-path → KANON),
2. Lerneinheit-Entwurf in ai-learning,
3. Verweis an der betroffenen Spec in SpecLab („Incident nach Release“).

## Anforderungen

- **A-1 Ereignis.** `incident.closed` (`sdlc-event/v1`) mit Nutzlast: Incident-ID, Schwere, betroffener Dienst, Zeitraum, Ursache (Text), Lehren (Liste), betroffene Commits/Releases, optional `spec_ref`.
- **A-2 Quellen.** Ein generischer Webhook-Empfänger in company-mcp nimmt Ereignisse aus Incident-Werkzeugen an (Adapter für Flightdeck, Jira Service Management, Opsgenie/PagerDuty – zuerst einer, Entscheidung T1) und übersetzt sie in `incident.closed`.
- **A-3 Spec-Zuordnung.** Fehlt `spec_ref`, ermittelt company-mcp über Release → Nachweis (WS-06) → enthaltene Specs die Kandidaten und schlägt sie vor; Zuordnung bestätigt ein Mensch.
- **A-4 Regelvorschlag.** company-skill-path erzeugt aus den Lehren einen Regelvorschlag (KI-gestützt über das Gateway, Datenklasse `vertraulich`) und reicht ihn als KANON-Vorschlag ein. Kurator entscheidet.
- **A-5 Lerneinheit.** ai-learning erzeugt einen Entwurf (unveröffentlicht) „Lehre aus Incident <ID>“ mit Quiz; Veröffentlichung durch Redaktion.
- **A-6 Spec-Hinweis.** SpecLab zeigt an der Spec-Version einen Hinweis mit Link zum Incident; Kennzahl K-6 (WS-07) zählt ihn.
- **A-7 Runbook.** Ein minimaler Incident-Prozess ist dokumentiert: Schweregrade, Rollen, Nachbetrachtung innerhalb 5 Arbeitstagen, Pflichtfelder für A-1.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein Incident mit zwei Lehren und `spec_ref`
- **Wenn** `incident.closed` eingeht
- **Dann** gibt es genau einen KANON-Vorschlag, einen unveröffentlichten Lerneinheit-Entwurf und einen Hinweis an der Spec-Version

### AK-2
- **Gegeben** ein Incident ohne `spec_ref`, Release mit zwei Specs
- **Wenn** er eingeht
- **Dann** werden beide Specs als Kandidaten zur Bestätigung angezeigt und nichts wird automatisch zugeordnet

### AK-3
- **Gegeben** dasselbe Ereignis kommt zweimal
- **Wenn** es verarbeitet wird
- **Dann** entsteht jeder Vorschlag nur einmal

## Nicht-Ziele

- Kein eigenes Incident-Management-Werkzeug.
- Keine automatische Veröffentlichung von Regeln oder Lerninhalten.
