# ADR-004: Frontend-Standard

Status: Angenommen · 10.11.2026 · Entscheidung aus WS-08 · Spec WS-08 / WS-13

## Kontext

Sieben von zehn Frontends nutzen React. Drei nutzen Angular (ai-learning, company-mcp, company-skill-path). Ein Zwangsumbau aller Angular-Frontends verzögert den Nachweis, ohne den Golden Path zu beweisen.

## Entscheidung

React ist der Standard für neue Oberflächen und für Umbauten, die ohnehin anstehen. Die bestehenden Angular-Frontends bleiben, bis das jeweilige Produkt aus anderen Gründen größer umgebaut wird (WS-13). Der Golden Path und der Nachweis hängen nicht an einer gemeinsamen UI-Bibliothek.

## Folgen

- Keine Angular-Migration vor WS-06 AK-1.
- Neue Seiten im Nachweis- und Gateway-Umfeld entstehen in React, wo das Host-Produkt React ist.
- ai-learning, company-mcp und company-skill-path behalten Angular, bis WS-13 startet.

## Alternativen

- Sofort alles auf React: hoher Aufwand, kein Beitrag zum Nachweis.
- Angular als Standard: widerspricht der Mehrheitslage und würde die React-Mehrheit umbauen.
