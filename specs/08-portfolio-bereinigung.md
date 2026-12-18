# WS-08: Portfolio-Bereinigung und Produktgrenzen

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Phase 1 Entscheidungen angenommen (ADR-001…004, 10.11.2026; ADR-001 und ADR-003 revidiert 16.11.2026, ADR-002 revidiert 12.12.2026) · Phase 3 Umsetzung laufend · Abhängigkeiten: keine

## Problem

Mehrere Projekte bedienen dieselbe Nutzeraufgabe:

| Nutzeraufgabe | Projekte heute | Überschneidung |
|---|---|---|
| Aufgaben umsetzen mit KI | ACTOR (Kanban, Agenten, Review-PR), Pontix (Jira-Sidecar, Review, Feedback-Backlog) | beide Ticket + KI + Review |
| Wissen abfragen | Alt-Wiki (Wiki aus Code), company-brain (Vault vs. Projekt, Drift), contextchat (Chat mit Kontext, pgvector) | drei Wege zu Antworten aus Doku/Code (konsolidiert per revidiertem ADR-003 in `company-brain`) |
| Skills verwalten | KANON (Paketmanager, Kurator-Freigabe, Lizenzprüfung), company-mcp (Katalog, Versionen, MCP-Auslieferung), company-skill-path (Skill-Plattform, Regelvorschläge, pgvector) | drei Speicher (Verbesserungsplan Punkt 5) |
| Lernen | ai-learning | – |
| Anforderungen | SpecLab | – |
| Review | Prüfstand (Pipeline), Pontix-Review, ACTOR `review-pr` | drei Review-Wege |

Folge: doppelte Pflege, unklare Antwort auf „Welches Werkzeug nutze ich wofür?“, Integrationsaufwand wächst quadratisch.

## Ziel

Pro Nutzeraufgabe genau ein führendes Produkt. Andere Projekte werden integriert, umgebaut oder eingestellt. Entscheidungen werden als ADRs festgehalten und danach umgesetzt.

## Entscheidungen

> **Stand 12.12.2026:** Die Entscheidungen unten sind die Fassung vom 10.11.2026. Inzwischen gilt: **ADR-001 (revidiert):** company-mcp ist die einzige Skill-Plattform, KANON und company-skill-path sind darin aufgegangen und archiviert. **ADR-002 (revidiert):** ACTOR ist das einzige Umsetzungssystem; Pontix und sein Duplikat `pons` sind entfernt. Die Übersichtsseite `sdlc-overview` ist nach `sdlc-plattform/site/` gezogen.

- **ADR-001 Skills (Fassung 10.11., überholt):** **KANON ist Quelle der Wahrheit** (hat Kurator-Freigabe, Lizenzprüfung, Rollen). company-mcp liefert freigegebene Skills per MCP aus (liest per Sync, speichert nicht selbst). company-skill-path wird zum **Regel-Workflow**: Regelvorschläge (aus Prüfstand, Incidents) werden Vorschläge in KANON; eigene Skill-Speicherung entfällt.
- **ADR-002 Umsetzung (Fassung 10.11., überholt):** **ACTOR ist der Golden Path** für Teams ohne Jira-Zwang. **Pontix bleibt Jira-Sidecar** für Teams, die in Jira arbeiten, nutzt aber dieselben Verträge (WS-01), dasselbe Gateway (WS-03) und Prüfstand als Review-Motor. Eigene Review-Logik in Pontix und ACTOR `review-pr` wird durch Prüfstand ersetzt.
- **ADR-003 Wissen (revidiert 16.11.2026):** **company-brain** (Open Brain) ist die einzige Wissens-Plattform und übernimmt Code-Wiki + `docgen` (aus Alt-Wiki) sowie Chat/Context-Ring/Ad-hoc-Uploads/Agenten (aus `contextchat`) unter strikter `AccessScope`-Bindung. Alt-Wiki und `contextchat` werden auf GitHub schreibgeschützt archiviert.
- **ADR-004 Frontend:** React als Standard (7 von 10 Frontends). Angular-Frontends (ai-learning, company-mcp, company-skill-path) bleiben, bis sie ohnehin größer umgebaut werden (WS-13).

## Anforderungen

- **A-1** Die vier ADRs liegen in `sdlc-plattform/adr/` im Format Kontext / Entscheidung / Folgen / Alternativen und sind vom Nutzer angenommen.
- **A-2** Eine Produktkarte `sdlc-plattform/PRODUKTKARTE.md`: pro Nutzeraufgabe führendes Produkt, Zielgruppe, Ein-Satz-Nutzen, Schnittstellen.
- **A-3 Skills (erledigt durch Konsolidierung 16.11.2026):** Skills, Freigabe und Regelvorschläge liegen nur noch in company-mcp; KANON und company-skill-path sind archiviert. Die frühere Migration nach KANON entfällt.
- **A-4 Review:** ACTOR ruft für Reviews den Prüfstand auf; der eigene Review-Prompt (`review-pr`) wird entfernt.
- **A-7 Umsetzung (12.12.2026):** Pontix und `pons` sind aus dem Workspace, dem Katalog (`archiviert`) und allen laufenden Dokumenten entfernt; SpecLab hat keinen Pontix-Validator mehr. Die GitHub-Repos `Arnold1307/veritas` und `Arnold1307/pons` werden archiviert.
- **A-8 Übersichtsseite (12.12.2026):** Die statische Übersichtsseite liegt in `sdlc-plattform/site/` und wird aus `site/content.py` gebaut; kein eigenes Repo.
- **A-5 Wissen (revidiert):** Alt-Wiki- und `contextchat`-Funktionalität werden vollständig in `company-brain` integriert (inkl. Ad-hoc-Uploads in PostgreSQL und `/mcp`-Server); beide Alt-Repos werden auf GitHub archiviert.
- **A-6** Jede Änderung wird in den READMEs der betroffenen Projekte und in `PROJEKTSTATUS.md` nachgezogen.

## Akzeptanzkriterien

### AK-1 *(entfällt, ADR-001 revidiert: keine KANON-Schreibstelle mehr)*
- **Gegeben** ADR-001 ist umgesetzt
- **Wenn** ein Skill in company-mcp per API angelegt werden soll
- **Dann** antwortet company-mcp mit 405 und Verweis auf KANON

### AK-2 *(entfällt, ADR-001 revidiert: keine Migration nach KANON)*
- **Gegeben** die Migration ist gelaufen
- **Wenn** der Abgleichbericht geöffnet wird
- **Dann** ist jeder Skill aus company-mcp und company-skill-path entweder in KANON vorhanden oder mit Grund als „nicht übernommen“ aufgeführt

### AK-3
- **Gegeben** ein Review in ACTOR
- **Wenn** es ausgelöst wird
- **Dann** stammt der Bericht von Prüfstand (`report.schema.json`) und erscheint im Nachweis (WS-06)

## Nicht-Ziele

- Kein Löschen von Repos. Eingestellte Teile werden archiviert.

## Risiken

- **Bestehende Nutzer** einzelner Produkte. Gegenmaßnahme: Übergangszeit mit Lesezugriff und Hinweis in der Oberfläche.
- **Fehlentscheidung bei ADR-002.** Sollte doch eine Jira-Zielgruppe entstehen, deckt der Jira-Sync von SpecLab Tickets ab; Pontix lässt sich aus dem Archiv (`Arnold1307/veritas`, lokale Sicherung) wiederherstellen.
