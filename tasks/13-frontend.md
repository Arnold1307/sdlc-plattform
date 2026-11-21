# WS-13 Frontend-Vereinheitlichung – Aufgaben

Spec: `specs/13-frontend.md` · Vor dem Start mit `superpowers:writing-plans` und dem Skill `frontend-design` verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Bestandsaufnahme: Farben/Schriften/Komponenten der 10 Frontends, Gemeinsamkeiten | `sdlc-plattform/frontend/BESTAND.md` | Review | A-1 |
| T2 | `@sdlc/design-tokens` (CSS-Variablen, Tailwind-Preset, Hell/Dunkel) | neues Repo-Paket `sdlc-ui/packages/design-tokens` | Snapshot-Test der erzeugten CSS | A-1 |
| T3 | `<sdlc-app-bar>` als Lit-Web-Component, Konfiguration der Werkzeug-Links, SSO-Benutzer | `sdlc-ui/packages/app-bar` | Komponententest; Einbau-Probe in einer React- und einer Angular-App | A-2 |
| T4 | `/goto?spec_ref=` in SpecLab, ACTOR, Alt-Wiki, company-mcp (Nachweise), Prüfstand-Web | jeweilige Frontends/Router | AK-1 als Playwright-Test im Golden Path | A-3, AK-1 |
| T5 | `@sdlc/ui-react` mit Statusabzeichen, Spec-Referenz, Kriterientabelle, Leerzustand | `sdlc-ui/packages/ui-react` | Storybook + Komponententests | A-4 |
| T6 | Einbau Tokens + App-Leiste in alle 10 Frontends | alle Frontends | visuelle Prüfung, AK-2 | A-1, A-2, AK-2 |
| T7 | Gemeinsame axe-Konfiguration und CI-Schritt | `sdlc-ui/packages/a11y-config`, je Repo E2E | AK-3 mit absichtlichem Fehler-PR | A-5, AK-3 |
