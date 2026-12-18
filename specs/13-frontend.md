# WS-13: Frontend-Vereinheitlichung

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 3 · Abhängigkeiten: WS-08 (ADR-004), WS-04 (SSO)

## Problem

Sieben Frontends nutzen React 19 (ACTOR, KANON, Pontix, SpecLab, company-brain, contextchat, Alt-Wiki), drei Angular 22 (ai-learning, company-mcp, company-skill-path). Jedes hat eigene Komponenten, Farben und Navigation. Für Nutzer wirken die Werkzeuge wie elf verschiedene Produkte, obwohl sie eine Kette bilden. company-mcp hat bereits Bibliotheken (`libs/shared/ui`, `auth`, `api`, `types`), aber nur für Angular.

## Ziel

Die Werkzeuge sehen aus wie eine Produktfamilie und sind untereinander verlinkt. Der Umbau der Frameworks ist **nicht** Ziel dieses Arbeitsbereichs.

## Anforderungen

- **A-1 Design-Tokens.** Ein Paket `@sdlc/design-tokens` (CSS-Variablen + Tailwind-Preset): Farben, Typografie, Abstände, Hell/Dunkel. Framework-unabhängig, damit React und Angular es nutzen.
- **A-2 App-Leiste.** Eine Web Component `<sdlc-app-bar>` (Lit, framework-unabhängig): Produktname, Wechsler zwischen den Werkzeugen (Links aus Konfiguration), Benutzer aus SSO, Kontext „aktuelle Spec“ (`spec_ref` als Query-Parameter weitergereicht).
- **A-3 Querverweise.** Überall, wo eine Spec, Aufgabe, ein Bericht oder eine Wiki-Seite erscheint, ist sie ein Link ins führende Werkzeug (Muster `https://<tool>/goto?spec_ref=<ref>@<version>`). Jedes Werkzeug implementiert `/goto`.
- **A-4 React-Komponenten.** `@sdlc/ui-react` mit den wiederkehrenden Bausteinen (Statusabzeichen, Spec-Referenz, Kriterientabelle aus WS-09, Leerzustand). Angular-Frontends bekommen nur Tokens und App-Leiste.
- **A-5 Barrierefreiheit.** axe-Prüfungen (wie in SpecLab-E2E) in allen Frontends mit gemeinsamer Regelbasis.
- **A-6 Neue Frontends** entstehen nur in React mit `@sdlc/ui-react` (ADR-004).

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein Nutzer sieht in ACTOR eine Aufgabe zur Spec `PW-RESET@3`
- **Wenn** er in der App-Leiste auf SpecLab wechselt
- **Dann** öffnet SpecLab genau diese Spec-Version

### AK-2
- **Gegeben** alle Frontends nutzen die Tokens
- **Wenn** der Nutzer den Dunkelmodus wählt
- **Dann** ist er in allen Werkzeugen aktiv (Einstellung im SSO-Profil oder gemeinsamem Cookie der Domain)

### AK-3
- **Gegeben** die axe-Prüfung in der CI
- **Wenn** ein Frontend eine Verletzung der Stufe „serious“ einführt
- **Dann** schlägt der Build fehl

## Nicht-Ziele

- Keine Migration der Angular-Frontends nach React.
- Kein gemeinsames Frontend (Micro-Frontends/Monorepo).
