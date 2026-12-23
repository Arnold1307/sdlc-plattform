# Einstieg in die SDLC-Plattform

Dieses Repository verbindet übergreifende Specs, Aufgaben, Entscheidungen,
Katalog und Integrationsmaterial für die SDLC-Projekte. Einzelne Produkte und
deren Implementierungen liegen in eigenen Repositories.

![Kette und Querschnittsaufgaben](docs/overview.svg)

## Orientierung

1. [Projektstatus](PROJEKTSTATUS.md) für den jüngsten datierten lokalen Stand und offene Abnahmen lesen.
2. [Produktkarte](PRODUKTKARTE.md) für Verantwortlichkeiten und [SDLC-Kette](docs/sdlc-kette.md) für Übergaben, Gates und Ereignisse nutzen.
3. Im [README](README.md) den passenden Arbeitsbereich mit Spec und Aufgaben auswählen; [ADR-005](adr/ADR-005-phasenprojekte.md) beschreibt den vorgeschlagenen Schnitt der Phasenprojekte.
4. Für einen ausführbaren lokalen Integrationsversuch die Voraussetzungen und Schritte im [Golden Path](golden-path/README.md) lesen. Der Standard-Release ist simuliert; lokale Ergebnisse sind kein Produktionsnachweis.

Der Stand ist gemischt: Integrationsbausteine und lokale Tests existieren,
neun Phasenprojekte sind schlanke Kommandozeilen-Werkzeuge ohne Nutzer außerhalb des Workspace. Historische Tabellen und
Pläne nicht mit aktueller Abnahme gleichsetzen.

## Dokumentation

[README](README.md) · [Architekturbild](docs/overview.svg) ·
[Projektstatus](PROJEKTSTATUS.md) · [Produktkarte](PRODUKTKARTE.md) ·
[SDLC-Kette](docs/sdlc-kette.md) · [Golden Path](golden-path/README.md) ·
[ADR-Register](adr/REGISTER.md)

## Lokale Testdaten

Dieses Repository ist Dokumentation und Workflow-Skripte, keine interaktive
Produktanwendung. Testkonten und Login-Screenshots sind nicht anwendbar;
Details zu lokalen Prüfungen: [docs/local-demo.md](docs/local-demo.md).

## Engineering-Leitfaden und Agenten

- [Engineering- und Spezifikationsleitfaden](docs/engineering-guide.md)
- [Agent-Anweisungen](AGENTS.md)
- [Skills](.agents/skills/) und [Agents](.agents/agents/)
