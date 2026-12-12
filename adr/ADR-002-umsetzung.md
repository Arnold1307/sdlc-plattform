# ADR-002: Umsetzungssystem und Golden Path

Status: Angenommen · 12.12.2026 · Entscheidung E2 · Spec WS-08 (revidiert die Fassung vom 10.11.2026)

## Kontext

ACTOR und Pontix bedienten beide „Aufgaben mit KI umsetzen und reviewen“. ACTOR ist Kanban mit Agenten und Review-Übergabe, Pontix war ein Jira-Sidecar. Die Erstfassung vom 10.11.2026 machte ACTOR zum Golden Path und behielt Pontix für eine sekundäre Zielgruppe (Teams in Jira). Pontix war damit eines der größten Projekte für eine Zielgruppe, die der USP und die Demo nicht brauchen. Zusätzlich lag Pontix doppelt im Workspace (Ordner `Pontix`, Remote `Arnold1307/veritas`, und Ordner `pons`, Remote `Arnold1307/pons`, gleiche Historie).

## Zielgruppe

Interne Plattform- und Entwicklungsteams ohne Jira-Zwang. Teams in Jira werden nicht mehr mit einem eigenen Produkt bedient; SpecLab hat einen Jira-Sync für Tickets.

## Entscheidung

ACTOR ist das **einzige** Umsetzungssystem und der Golden Path. Pontix (inkl. des Duplikats `pons`) wird aus dem Portfolio entfernt. Reviews laufen ausschließlich über den Prüfstand; ACTOR `review-pr` weicht dem Prüfstand.

## Folgen

- WS-05 baut nur den ACTOR-Pfad (unverändert).
- Der optionale Pontix-Validator in SpecLab ist entfernt; es gilt die lokale Strukturprüfung gegen `factory-spec/v1`.
- Lokale Klone `Pontix` und `pons` sind entfernt (12.12.2026), Sicherung als Git-Bundle und Arbeitskopie unter `C:\Develop\_archiv`. Offen: `Arnold1307/veritas` und `Arnold1307/pons` auf GitHub archivieren.
- Ticket-Plan muss im Vertrag ankommen (WS-15), sonst zeigt der Golden Path eine Spec ohne Arbeitspakete.
- ACTOR soll sich zum allgemeinen Projektmanagement-Werkzeug entwickeln (Workflow-Status unabhängig von Agenten); dafür ist eine eigene Spec nötig.

## Alternativen

- Pontix als Jira-Sidecar behalten (Fassung vom 10.11.2026): verworfen, weil kein Team im Zielbild Jira voraussetzt und der Pflegeaufwand den Nutzen übersteigt.
- Pontix als einziger Pfad: nur sinnvoll bei überwiegender Jira-Nutzung; trifft nicht zu.
