# WS-08 Portfolio-Bereinigung – Aufgaben

Spec: `specs/08-portfolio-bereinigung.md`. T1–T5 sind Entscheidungsarbeit (Phase 1), T6–T12 Umsetzung (Phase 3, vor Start mit `superpowers:writing-plans` verfeinern).

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Zielgruppe klären: Wer kauft/nutzt (internes Plattformteam, Kunden-Teams, Branche)? Jira-Anteil? Ergebnis als Abschnitt in ADR-002 | `sdlc-plattform/adr/ADR-002-umsetzung.md` | Nutzer nimmt an | ADR-002 | ✅ |
| T2 | ADR-001 Skills schreiben (inkl. Datenmodellvergleich der drei Speicher) | `adr/ADR-001-skills.md` | Nutzer nimmt an | A-1 | ✅ |
| T3 | ADR-003 Wissen und ADR-004 Frontend schreiben | `adr/ADR-003-wissen.md`, `adr/ADR-004-frontend.md` | Nutzer nimmt an | A-1 | ✅ |
| T4 | Produktkarte | `PRODUKTKARTE.md` | Review | A-2 | ✅ |
| T5 | `PROJEKTSTATUS.md` und READMEs um Rolle laut Produktkarte ergänzen (je ein Absatz) | alle Repos | Review | A-6 |
| T6 | Skill-Migration: Export aus company-mcp (`/api/v1/items`) und company-skill-path, Import in KANON, Abgleichbericht | `sdlc-plattform/migration/skills/` | AK-2 an Kopie der Daten | A-3, AK-2 |
| T7 | company-mcp: Skill-Schreibendpunkte → 405 mit Verweis; Katalog nur aus KANON-Sync | company-mcp `catalog/` | AK-1 als Test | A-3, AK-1 |
| T8 | company-skill-path: Regelvorschläge erzeugen KANON-Vorschläge; eigene Skill-Ablage nur noch lesend | company-skill-path `backend` | Test: Vorschlag → KANON-API-Aufruf (WireMock) | A-3 |
| T9 | Pontix: Review über Prüfstand (Container-Aufruf oder CI-Job), eigene Review-Prompts entfernen | Pontix `jira-agent-sidecar` | AK-3 als Integrationstest mit Prüfstand-Fixture | A-4, AK-3 |
| T10 | ACTOR: `review-pr` über Prüfstand | ACTOR `backend` | Test wie T9 | A-4 |
| T11 | contextchat: MCP-Client auf openwiki und company-brain; Hinweis „Quelle: openwiki/brain“ in Antworten | contextchat `backend` | Test: Frage → MCP-Aufrufe an beide (Mock) | A-5 |
| T12 | company-brain auf Phase 1 reduzieren (Verbesserungsplan Punkt 4), sobald Spec freigegeben | company-brain | laut dortigem Plan | ADR-003 |
