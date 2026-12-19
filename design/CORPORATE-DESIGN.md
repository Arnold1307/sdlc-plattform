# SDLC Corporate Design

Gemeinsame Gestaltung für alle Oberflächen der SDLC-Plattform (ai-learning, SpecLab, company-brain, company-mcp, ACTOR, Pipeline-Bericht, Plattform-Site).

## Grundsätze

- **Eine Quelle:** [tokens.css](tokens.css) ist die verbindliche Liste der Werte. Jedes Projekt übernimmt sie in seine Theme-Datei, unter eigenem Namen (siehe Tabelle unten).
- **Nur Variablen:** Komponenten verwenden Theme-Variablen oder Tailwind-Token-Klassen, nie harte Hex-Werte. Ausnahmen sind unten dokumentiert.
- **Hell als Standard:** Helle Flächen, dunkler Text, Markenblau für Aktionen. Ein Dunkelmodus ist nur dort vorgesehen, wo das Projekt ihn bereits hatte (company-mcp, SpecLab, Plattform-Site); er nutzt dieselben Variablen mit anderen Werten.
- **Status immer doppelt:** Farbe plus Text oder Symbol, nie Farbe allein.

## Farben

| Rolle | Token | Wert |
|---|---|---|
| Marke, Aktionen | `--color-primary` | `#0C5CAB` |
| Hover auf Marke | `--color-primary-hover` | `#0A4E91` |
| Dunkle Flächen | `--color-deep` | `#0B2545` |
| Erfolg (Fläche / Text) | `--color-success` / `--color-success-text` | `#10B981` / `#047857` |
| Warnung (Fläche / Text) | `--color-warning` / `--color-warning-text` | `#F59E0B` / `#92400E` |
| Fehler (Fläche / Text) | `--color-danger` / `--color-danger-text` | `#EF4444` / `#B91C1C` |
| Seite | `--color-surface` | `#F5F7FA` |
| Karten | `--color-surface-1` | `#FFFFFF` |
| Text | `--color-text` / `--color-text-muted` | `#0F172A` / `#475569` |
| Sekundärtext (4,5:1 auf Seite) | `--color-text-subtle` | `#5B6778` |

Kontrast: Fließtext erreicht mindestens 4,5:1 auf der Seitenfläche. Text auf Status- und Markenflächen verwendet die Textvarianten (`-text`) oder `--color-on-primary`.

## Typografie

- Schrift: **IBM Plex Sans** (Fließtext, Überschriften) und **IBM Plex Mono** (Code, IDs).
- Größen: `--text-xs` (12 px) bis `--text-2xl` (32 px), Grundgröße 16 px.
- Einbindung: lokal ausliefern, keine Schriftdienste von Drittanbietern. Die Projekte nutzen `@fontsource/ibm-plex-*` (Vite, Angular, React) bzw. `@font-face` mit Dateien aus dem eigenen Projekt (Pipeline, Plattform-Site). Ein Test in SpecLab erzwingt das.

## Form

- Radius: `--radius-md` (8 px) für Felder und Buttons, `--radius-lg` (12 px) für Karten und Dialoge.
- Felder: `--color-field-border` (`#7C899B`, mindestens 3:1 Kontrast auf Weiß), 44 px Mindesthöhe und IBM Plex Sans.
- Abstände im 8-pt-Raster (`--sp-1` = 8 px).
- Schatten: `--shadow-sm`, `--shadow-md`, `--shadow-lg`, jeweils hell.

## Seiten und Screens

- **Layouts bleiben produktspezifisch:** Navigation, Seitenaufbau und Arbeitsabläufe werden nicht durch ein gemeinsames Template ersetzt. Gemeinsame Tokens und Komponenten sorgen für die visuelle Verbindung.
- **Seitenhintergrund und Inhalt:** Seiten verwenden die Theme-Fläche; Inhalte erhalten eine klare, linksbündige Überschrift, optional eine kurze Einleitung und ausreichend Abstand zur Navigation.
- **Hierarchie:** Eine H1 pro Hauptansicht, danach H2/H3 in Reihenfolge. Überschriften verwenden IBM Plex Sans und die gemeinsame Größenskala; Hilfstexte bleiben lesbar und kontrastreich.
- **Flächen:** Karten, Dialoge und zusammengehörige Bereiche nutzen `--color-surface-1`, `--radius-lg` und dezente Rahmen oder Schatten. Nicht jede Inhaltsgruppe braucht eine zusätzliche Karte.
- **Listen und Tabellen:** Zeilen sind klar getrennt, Spaltenüberschriften sichtbar und lange Inhalte auf kleinen Viewports horizontal bedienbar, ohne die gesamte Seite zu verbreitern.
- **Responsive Verhalten:** Seitenränder und Spalten passen sich schmalen Viewports an. Navigation und Aktionen bleiben erreichbar; Inhalte verursachen keinen horizontalen Overflow auf Seitenebene.
- **Dunkelmodus:** Bestehende Dunkelmodi bleiben erhalten. Komponenten beziehen Flächen, Text und Rahmen aus den jeweiligen Theme-Variablen, statt helle Farben fest einzutragen.

## Fokus und Barrierefreiheit

- Sichtbarer Fokusring überall: 3 px, Farbe `--color-border-focus`.
- Bewegung respektiert `prefers-reduced-motion`.
- Fokusring: 3 px mit 2 px Abstand. Klick- und Tippflächen mindestens 40 px; Formulareingaben mindestens 44 px.

## Screen-Prüfung

Bei Änderungen an einer Hauptansicht mindestens einen breiten und einen schmalen Viewport prüfen. Die Prüfung umfasst Seiten-Overflow, Überschriftenhierarchie, Inhaltsabstände, Kontrast, Fokusführung und den vorhandenen Dunkelmodus. Eine Screenshot-Prüfung dokumentiert die Ansicht, ersetzt aber keine Tastatur- oder Kontrastprüfung.

## Namen je Projekt

Die Projekte behalten ihre gewachsenen Variablennamen. Die Werte stimmen mit `tokens.css` überein, außer bei den Abweichungen unten.

| Projekt | Theme-Datei | Variablen-Präfix |
|---|---|---|
| ai-learning | `frontend/src/styles.scss` | `--color-*` (wie `tokens.css`) |
| SpecLab | `frontend/src/index.css` | `--primary`, `--background`, `--hint`, … (shadcn-Stil) |
| company-brain | `frontend/src/shared/tokens.css` | `--vault`, `--code`, `--drift`, `--wait-f`, `--ink`, `--soft`, `--line`, `--canvas`, `--paper` |
| company-mcp | `frontend/apps/admin/src/styles.scss` | `--tpr-*` (z. B. `--tpr-surface`, `--tpr-muted`, `--tpr-accent`) |
| ACTOR | `frontend/src/renderer/src/index.css` | Tailwind-Klassen `bg-bg-surface`, `text-fg`, `text-fg-muted`, `border-border`, `bg-accent` |
| Pipeline-Bericht | `web/styles.css` | Literale in der Datei (statisch, ohne Variablen) |
| Plattform-Site | `site/assets/style.css` | `--ink`, `--muted`, `--paper`, `--mono`, Kettenfarben `--chain-liefer` … `--chain-klammer` |

## Bewusste Abweichungen

Eine Abweichung ist ein Fehler, sofern sie hier nicht steht.

- **Sekundärtext:** company-mcp und ACTOR nutzen `#5B6778` für sekundären Text (entspricht `--color-text-subtle`), statt `--color-text-muted` (`#475569`). Beide erfüllen 4,5:1.
- **Rahmen:** `tokens.css` definiert Rahmen als Transparenz (`rgba(15, 23, 42, 0.10)`). Die Projekte nutzen feste Farbe `#E2E8F0` (sichtbar gleich auf `#F5F7FA`).
- **Datenfarben in ACTOR:** Agenten-, Mitglieder-, Scope- und Diagrammfarben stehen zentral in `ACTOR/frontend/src/renderer/src/shared/dataPalette.ts` (`DATA`). Komponenten importieren daraus statt Hex-Werte zu schreiben. Der Guard `design-tokens.test.ts` erlaubt Hex-Werte nur in dieser Datei.
- **Weiß auf farbigen Flächen:** Balken mit Text (Gantt-Balken), Avatare und Akzent-Buttons nutzen Weiß als Textfarbe. Das gilt bewusst für Flächen mit kräftiger Farbe.
- **Overlays mit Alpha:** `bg-black/…` für Modale, `rgba`/8-stellige Hex-Werte (`#ffffff20`) für Trennlinien und Flächen auf dunklem Grund (company-brain Assistenten-Panel), `rgba` im Status-Badge über Video (ai-learning). Die Guards erfassen nur 3- und 6-stellige Hex-Werte.
- **Syntax-Highlighting:** ai-learning `lesetext.component.ts` hat feste Farben für Code-Token. Der Guard in ai-learning erlaubt das.
- **Persona-Fallback in SpecLab:** Die Farbe wird per `var(--muted-foreground)` gesetzt, wenn eine Persona keine Farbe hat.
- **Login-Karte company-mcp:** Die Karte folgt nur den Token-Werten: hell im Hellmodus, dunkel im Dunkelmodus. Ein eigener Dunkelblock, der die Karte umdrehte, war fehlerhaft und wurde entfernt.

## Übernahme in den Projekten

Alle Projekte behalten ihre vorhandene Seitenstruktur. Die folgenden Stände beschreiben die gemeinsame visuelle Basis und die projektspezifischen Prüfschritte; sie sind keine Vorgabe, Ansichten oder Arbeitsabläufe zu vereinheitlichen.

| Projekt | Stand |
|---|---|
| ai-learning | Token-Werte hell, dunkle Overlays ersetzt. Formulareingaben mit kontrastreicher Feldkante, einheitlicher Höhe und Fokuszustand. Build und 421 Unit-Tests grün. Guard `e2e/design-tokens.spec.ts` (keine Hex-Werte außer `lesetext`). |
| SpecLab | Token-Werte hell mit dunklem Gegenstück, IBM Plex lokal (`@fontsource`). Formulareingaben und Selects an Feldhöhe, Kontrast und Fokus angepasst. Build, Kontrastprüfung, 239 Tests (inkl. Guard) grün. |
| company-brain | Token-Werte hell, IBM Plex lokal. Nicht genutzte `@fontsource-variable`-Pakete entfernt. Literale in `index.css` auf Tokens (Assistenten-Panel über `--on-deep-*`). Eingabefeld-Rahmen auf den gemeinsamen Kontrastwert angehoben. Build und 111 Tests (inkl. Guard) grün. |
| company-mcp | `--tpr-*` hell und dunkel, IBM Plex lokal. Formularfelder erhalten kontrastreiche Ränder, einheitliche Mindesthöhe und Fokuszustände. Build erfolgreich. |
| ACTOR | `@theme` hell, IBM Plex lokal. Formularfelder und Scrollbars auf die hellen Corporate-Tokens abgestimmt; Fokuszustand vereinheitlicht. Build und 68 Tests (inkl. Guard) grün. |
| Pipeline-Bericht | Farben umgestellt, IBM Plex in `web/fonts/`. Interaktive Filter und Feedbackfelder an Höhe, Feldkontrast und Fokusstil angepasst. |
| Plattform-Site | Hell- und Dunkelvariante umgestellt, Kettenfarben dokumentiert, IBM Plex in `assets/fonts/` und `docs/assets/fonts/`. `build.py` läuft durch. |

## Guards

Jedes Frontend prüft automatisch, dass keine harten Hex-Farben in Komponenten stehen:

| Projekt | Guard | Erlaubt |
|---|---|---|
| ai-learning | `e2e/design-tokens.spec.ts` (Playwright) | `lesetext.component.ts` (Code-Highlighting) |
| SpecLab | `src/design-tokens.test.ts` (Vitest) | `index.css` (Tokens) |
| company-brain | `src/design-tokens.test.ts` (Vitest) | `index.css`, `shared/tokens.css` |
| company-mcp | `apps/admin/src/design-tokens.spec.ts` (Jest) | `styles.scss` (Tokens) |
| ACTOR | `src/renderer/src/design-tokens.test.ts` (Vitest) | `shared/dataPalette.ts` (Datenfarben); zusätzlich kein `slate-*` |

Der Guard wurde mit einem absichtlichen Verstoß geprüft und schlägt an. Eine neue Ausnahme braucht einen Eintrag in der Liste oben und in "Bewusste Abweichungen".

## Offen

- **Sichtprüfung:** Die company-brain-Startansicht wurde in der lokalen Demo bei 1280 × 800 geprüft. Für ACTOR steht die authentifizierte Browser-Prüfung noch aus; die Konten in den Seed-Dateien liegen nur als Hashes vor.
- **Namensangleichung:** Die Projekte haben unterschiedliche Variablennamen. Eine Vereinheitlichung wäre ein eigener Umbau und ist nicht geplant.

## Änderungen

Änderungen an Tokens erfolgen zuerst in `tokens.css`, danach in den Projekt-Kopien. Eine Abweichung in einem Projekt ist ein Fehler, sofern sie oben unter "Bewusste Abweichungen" steht.
