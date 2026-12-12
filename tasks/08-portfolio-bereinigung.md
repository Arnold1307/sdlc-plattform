# WS-08 Portfolio-Bereinigung – Aufgaben

Spec: `specs/08-portfolio-bereinigung.md`. T1–T5 sind Entscheidungsarbeit (Phase 1), T6–T12 Umsetzung (Phase 3, vor Start mit `superpowers:writing-plans` verfeinern).

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Zielgruppe klären: Wer kauft/nutzt (internes Plattformteam, Kunden-Teams, Branche)? Jira-Anteil? Ergebnis als Abschnitt in ADR-002 | `sdlc-plattform/adr/ADR-002-umsetzung.md` | Nutzer nimmt an | ADR-002 | ✅ |
| T2 | ADR-001 Skills schreiben (inkl. Datenmodellvergleich der drei Speicher) | `adr/ADR-001-skills.md` | Nutzer nimmt an | A-1 | ✅ |
| T3 | ADR-003 Wissen und ADR-004 Frontend schreiben | `adr/ADR-003-wissen.md`, `adr/ADR-004-frontend.md` | Nutzer nimmt an | A-1 | ✅ |
| T4 | Produktkarte | `PRODUKTKARTE.md` | Review | A-2 | ✅ |
| T5 | `PROJEKTSTATUS.md` und READMEs um Rolle laut Produktkarte ergänzen (je ein Absatz) | alle Repos | Review | A-6 |
| T6 | *(entfällt, ADR-001 revidiert)* Skill-Migration: Export aus company-mcp (`/api/v1/items`) und company-skill-path, Import in KANON, Abgleichbericht | `sdlc-plattform/migration/skills/` | AK-2 an Kopie der Daten | A-3, AK-2 |
| T7 | *(entfällt, ADR-001 revidiert)* company-mcp: Skill-Schreibendpunkte → 405 mit Verweis; Katalog nur aus KANON-Sync | company-mcp `catalog/` | AK-1 als Test | A-3, AK-1 |
| T8 | *(entfällt, company-skill-path in company-mcp aufgegangen)* company-skill-path: Regelvorschläge erzeugen KANON-Vorschläge; eigene Skill-Ablage nur noch lesend | company-skill-path `backend` | Test: Vorschlag → KANON-API-Aufruf (WireMock) | A-3 |
| T9 | *(entfällt, Pontix entfernt 12.12.2026)* Pontix: Review über Prüfstand | — | — | A-4 | ✅ |
| T10 | ACTOR: `review-pr` über Prüfstand | ACTOR `backend` | AK-3 als Integrationstest mit Prüfstand-Fixture | A-4, AK-3 |
| T11 | *(umgesetzt gemäß revidiertem ADR-003)* Integration von Alt-Wiki (`wiki` + `docgen`) und `contextchat` (`context`, `chat`, `agent`, `mcpclient`) in `company-brain`, Deprecation-Banner + Katalog-Archivierung beider Alt-Repos | `company-brain`, `sdlc-plattform` | `./mvnw verify`, `npm run check`, `catalog-check.py` grün | A-5, A-6 | ✅ |
| T13 | Pontix und `pons` entfernen: Sicherung nach `C:\Develop\_archiv`, lokale Klone und Worktrees löschen, SpecLab-Validator ausbauen, Katalog und Doku nachziehen | `SpecLab`, `sdlc-plattform`, Doku aller Repos | `catalog-check.py` OK, SpecLab-Tests grün | A-7 | ✅ (GitHub-Archivierung offen) |
| T14 | `sdlc-overview` nach `sdlc-plattform/site/` übernehmen, ohne Pontix neu bauen | `sdlc-plattform/site/` | `python site/build.py` ohne Fehler | A-8 | ✅ |
| T12 | *(obsolet)* `company-brain`-Verkleinerung entfallen — `company-brain` ist zur einheitlichen Wissens-Plattform ausgebaut | `company-brain` | ADR-003 (16.11.2026) | ADR-003 | ✅ |
