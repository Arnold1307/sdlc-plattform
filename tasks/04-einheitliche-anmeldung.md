# WS-04 Einheitliche Anmeldung – Aufgaben

Spec: `specs/04-einheitliche-anmeldung.md` · Vor dem Start mit `superpowers:writing-plans` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Entra-Konzept: App-Registrierungen je Dienst, App-Rollen laut Spec A-3, Gruppen pro Fachrolle, Mandantenquelle festlegen; als ADR | `sdlc-plattform/adr/ADR-005-entra-id.md` | Review durch Nutzer und Entra-Admin | A-2, A-3 |
| T2 | Bibliothek `sdlc-security`: Auto-Konfiguration Resource Server (Issuer, Audience), `@RequiresAppRole`, Gruppenabbildung aus `sdlc.security.group-roles.*`, Fail-fast für `SDLC_LOCAL_LOGIN` außerhalb `dev` | `sdlc-contracts/java-security/` | Tests mit `mock-oauth2-server`: Token ohne Rolle → 403; Gruppe → Rolle; Fail-fast-Test (AK-4) | A-1, A-2, A-8, AK-2, AK-4 |
| T3 | Mock-OIDC für lokal und Golden Path; Testbenutzer und Test-Apps mit Rollen | `sdlc-plattform/golden-path/mock-oidc/config.json` | Token-Abruf per `curl` liefert erwartete Claims | A-7 |
| T4 | ACTOR: Endpunkte Spec-Import, Handoff, Review-Feedback auf App-Rollen; Legacy-Token-Schalter | ACTOR `backend` | AK-2 als Test; Legacy aus → statischer Token 401 | A-3, A-6, AK-2 |
| T5 | company-mcp: `catalog.sync`, `ledger.write`, `llm.invoke` | company-mcp `iam/`, `oauth2/` | je ein 403-Test ohne Rolle | A-3 |
| T6 | company-skill-path: `rule.propose`; Audit mit App-Identität; `SKILL_PATH_SERVICE_USER_EMAIL` entfernen | company-skill-path `backend` | AK-5 als Test | A-3, A-4, AK-5 |
| T7 | Absender auf Client Credentials: SpecLab (an ACTOR), KANON (Sync), Pipeline (Handoff, Kosten, Regelvorschlag), Gateway-Aufrufer (alle) – Token-Cache und einmalige Wiederholung bei 401 | jeweilige HTTP-Clients; Pipeline `src/pruefstand/auth.py` | AK-3 als Test je Absender (WireMock antwortet erst 401, dann 200) | A-3, A-5, AK-3 |
| T8 | Oberflächen auf Entra-SSO: SpecLab (lokale Konten nur `dev`), KANON, ai-learning, company-skill-path, contextchat, company-brain (Benutzerdatenbank → Konten werden beim ersten Login aus Token angelegt) | jeweilige `SecurityConfig` und Frontend-Login | E2E (Playwright gegen Mock-OIDC): Login in einer App, Wechsel in zweite ohne Passwort (AK-1) | A-1, A-2, AK-1 |
| T9 | Legacy-Tokens abschalten und aus Doku/`.env.example` entfernen; Hinweise im CHANGELOG | alle betroffenen Repos | Suche nach `SERVICE_TOKEN` in Konfigurationen leer | A-6 |
