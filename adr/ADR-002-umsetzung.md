# ADR-002: Umsetzungssystem und Golden Path

Status: Angenommen · 10.11.2026 · Entscheidung E2 · Spec WS-08

## Kontext

ACTOR und Pontix bedienen beide „Aufgaben mit KI umsetzen und reviewen“. ACTOR ist Kanban mit Agenten und Review-Übergabe. Pontix ist Jira-Sidecar. Zwei Golden Paths verdoppeln Verträge, Trace und Nachweis.

## Zielgruppe

Primär: interne Plattform- und Entwicklungsteams ohne Jira-Zwang. Sekundär: Teams, die in Jira bleiben und denselben Nachweis brauchen. Der sichtbare Produktnachweis (WS-06) hängt an einem Pfad.

## Entscheidung

ACTOR ist der Golden Path. Pontix bleibt Jira-Sidecar für Teams in Jira und nutzt dieselben Verträge (`factory-spec/v1`, Empfangsbestätigung), dasselbe KI-Gateway und denselben Prüfstand als Review-Motor. Eigene Review-Prompts in Pontix und ACTOR `review-pr` weichen dem Prüfstand.

## Folgen

- WS-05 baut nur den ACTOR-Pfad.
- Pontix behält Jira-Anbindung und Feedback-Intake; Review-Berichte kommen vom Prüfstand.
- Ticket-Plan muss im Vertrag ankommen (WS-15), sonst zeigt der Golden Path eine Spec ohne Arbeitspakete.

## Alternativen

- Pontix als einziger Pfad: sinnvoll nur, wenn die Zielgruppe überwiegend Jira nutzt. Das trifft für den aktuellen USP und die Demo nicht zu.
- Zwei gleichwertige Pfade: verdoppelt Nachweis und Trace ohne zusätzlichen Nutzen für den einen Satz.
