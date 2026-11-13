# WS-20 Architektur- und Design-Stufe – Aufgaben

Spec: `specs/20-architektur-und-design.md` · Status: T6 umgesetzt (lokal), übrige Aufgaben geplant. Vor dem Start mit `superpowers:writing-plans` verfeinern.

**T6 erledigt 13.11.2026:** `scripts/adr-register.py` mit 11 Tests (zuerst rot), Register `adr/REGISTER.md` über 4 ADRs. Auffällig: Die vorhandenen ADRs nennen Specs als „Spec WS-08“, das Skript erwartet `specs/NN-…md`. Die Spalte „betroffene Specs“ ist deshalb leer. Entscheidung nötig: Format der ADRs oder Auflösungsregel.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Abschnitt `## Design` (ADRs, Schnittstellen, Risiken) in Formatbeschreibung, Schema und Fixtures; Minor-Version | `sdlc-contracts/docs/factory-spec-v1.md`, `schemas/`, `fixtures/factory-spec/` | Konformitätstests Java und Python, alte Fixtures bleiben gültig | A-1, AK-2 |
| T2 | Parser in Java und Python um den optionalen Abschnitt erweitern | `sdlc-contracts/java`, `sdlc-contracts/python` | Unit-Tests: mit/ohne Abschnitt | A-1, AK-2 |
| T3 | SpecLab: Design-Abschnitt im Editor, Export, Qualitätsbefund „Bedrohungsmodell fehlt“ bei kritischem Kriterium | SpecLab `spec/` | Integrationstest Export; Test für Befund | A-1, A-2, AK-1 |
| T4 | SpecLab: Workflow-Stufe `design-review` in Vorlage `security-review` | SpecLab `workflow/`, `resources/workflows/` | Workflow-Test | A-3 |
| T5 | Konsumenten auf neue Vertragsversion heben (ACTOR, Pontix, Pipeline, ai-learning) | jeweilige Repos | Vertragstests grün | AK-2 |
| T6 | ADR-Register-Skript über alle Repos | `sdlc-plattform/scripts/adr-register.py`, `adr/REGISTER.md` | pytest mit Beispiel-ADRs | A-4 |
| T7 | Prüfstand-Hinweis für fehlende oder abgelöste ADRs | Pipeline `src/pruefstand/` | pytest | A-5, AK-3 |
| T8 | Nachweis: ADR-IDs, akzeptierte Risiken, Lücke `THREAT_MODEL_MISSING` | company-mcp `evidence/`, `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json` | Builder-Test | A-6, AK-4 |
