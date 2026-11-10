# ADR-001: Quelle der Wahrheit für Skills

Status: Angenommen · 10.11.2026 · Entscheidung E1 · Spec WS-08

## Kontext

Drei Projekte speichern oder liefern Skills: KANON (Paketmanager mit Kurator-Freigabe und Lizenzprüfung), company-mcp (Katalog und MCP-Auslieferung) und company-skill-path (Skill-Plattform mit Regelvorschlägen). Doppelte Pflege und unklare Schreibrechte wachsen mit jeder Integration.

## Entscheidung

KANON ist die einzige Schreibstelle und die Quelle der Wahrheit für Skills. company-mcp liefert freigegebene Skills per Sync und MCP aus und speichert sie nicht als eigene Wahrheit. company-skill-path wird zum Regel-Workflow: Regelvorschläge aus Prüfstand und Incidents werden Vorschläge in KANON; die eigene Skill-Speicherung entfällt nach der Migration.

Die Herkunft importierter Skills muss vor dem Abschalten fremder Schreibwege geprüft sein (WS-16).

## Folgen

- Skill-Migration mit Abgleichbericht (WS-08 T6).
- Schreib-APIs in company-mcp und company-skill-path antworten danach mit 405 und Verweis auf KANON.
- Prüfstand liest Regeln nach der Umschaltung nur aus dem company-mcp-Katalog (KANON-Sync).
- Euro-Budget für KI-Aufrufe entsteht im Gateway (WS-03), nicht ein zweites Mal in company-skill-path.

## Alternativen

- company-mcp als Quelle: hat Auslieferung und Kosten, aber keine Kurator-Freigabe und Lizenzprüfung wie KANON.
- company-skill-path als Quelle: hat Vorschläge und Vektoren, aber die Freigabegrenze gehört laut Produktvertrag zu KANON.
