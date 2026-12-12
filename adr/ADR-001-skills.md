# ADR-001: Quelle der Wahrheit für Skills

Status: Angenommen · 16.11.2026 · Entscheidung E1 · Spec WS-08 (revidiert die Fassung vom 10.11.2026; Dokumentation nachgezogen am 12.12.2026)

## Kontext

Drei Projekte speicherten oder lieferten Skills: KANON (Paketmanager mit Kurator-Freigabe und Lizenzprüfung), company-mcp (Katalog und MCP-Auslieferung) und company-skill-path (Skill-Plattform mit Regelvorschlägen). Die Erstfassung vom 10.11.2026 machte KANON zur einzigen Schreibstelle und ließ alle drei Repos bestehen. Drei Backends mit getrennten Datenbanken und Berechtigungsmodellen verdoppelten dennoch Pflege und Integration.

## Entscheidung

`company-mcp` ist die **einzige** Skill-Plattform und die Quelle der Wahrheit für Skills. Die Funktionen von KANON (Kurator-Freigabe, Lizenz- und Herkunftsprüfung, Versionen) und company-skill-path (Regelvorschläge, persönliche Skills, Eval Lab) sind in company-mcp aufgegangen (Konsolidierung 16.11.2026, Flyway `V24`/`V25`). KANON und company-skill-path sind auf GitHub schreibgeschützt archiviert; die lokalen Klone sind entfernt.

Die Herkunft importierter Skills bleibt Pflicht (WS-16).

## Folgen

- Ein Katalog, eine Datenbank, ein Berechtigungsmodell (Row-Level Security je Mandant).
- Regelvorschläge aus Prüfstand und Incidents landen als Vorschläge in company-mcp (`/admin/proposals`) und durchlaufen dort die Freigabe.
- Prüfstand liest Regeln aus dem company-mcp-Katalog.
- Euro-Budget für KI-Aufrufe entsteht im Gateway von company-mcp (WS-03).
- Die Skill-Migration nach KANON (frühere Fassung von WS-08 T6) entfällt.

## Alternativen

- KANON als Quelle, company-mcp nur Auslieferung (Fassung vom 10.11.2026): verworfen, weil drei Dienste mit Sync mehr Pflege als Nutzen erzeugen.
- company-skill-path als Quelle: hat Vorschläge und Vektoren, aber weder Auslieferung noch Gateway.
