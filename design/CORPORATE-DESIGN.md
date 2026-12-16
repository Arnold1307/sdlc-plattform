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
- Abstände im 8-pt-Raster (`--sp-1` = 8 px).
- Schatten: `--shadow-sm`, `--shadow-md`, `--shadow-lg`, jeweils hell.

## Fokus und Barrierefreiheit

- Sichtbarer Fokusring überall: 3 px, Farbe `--color-border-focus`.
- Bewegung respektiert `prefers-reduced-motion`.
- Mindestziel für Klick- und Tippflächen: 40 px.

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
- **Agenten-Spaltenfarben in ACTOR:** Violett, Blau, Türkis, Gelb, Grün, Orange, Rot, Pink. Das sind Datenfarben zur Unterscheidung der Spalten und kein Teil der Markenpalette.
- **Weiß auf farbigen Flächen:** Balken mit Text (Gantt-Balken), Avatare und Akzent-Buttons nutzen Weiß als Textfarbe. Das gilt bewusst für Flächen mit kräftiger Farbe.
- **Overlays:** `bg-black/…` für Modale und `rgba` im Status-Badge über Video (ai-learning).
- **Syntax-Highlighting:** ai-learning `lesetext.component.ts` hat feste Farben für Code-Token. Der Guard in ai-learning erlaubt das.
- **Login-Karte company-mcp:** Im Dunkelmodus wie im Hellmodus eine dunkle Fläche, nur über die Token-Werte gesteuert. Ein eigener Dunkelblock war fehlerhaft und wurde entfernt.

## Übernahme in den Projekten

| Projekt | Stand |
|---|---|
| ai-learning | Token-Werte hell, dunkle Overlays ersetzt. Build und 418 Unit-Tests grün. Guard `e2e/design-tokens.spec.ts` (keine Hex-Werte außer `lesetext`). |
| SpecLab | Token-Werte hell mit dunklem Gegenstück, IBM Plex lokal (`@fontsource`). Lint, 238 Tests, Build grün. |
| company-brain | Token-Werte hell, IBM Plex lokal. Nicht genutzte `@fontsource-variable`-Pakete entfernt. Literale in `index.css` auf Tokens. Build und 102 Tests grün. |
| company-mcp | `--tpr-*` hell und dunkel, IBM Plex lokal. Verweise auf nicht definierte Variablen auf Tokens umgestellt. Login-Dunkelblock entfernt. Lint, Tests und Build (ohne Cache) grün. Login und Dashboard im Browser geprüft. |
| ACTOR | `@theme` hell, IBM Plex lokal. Dunkle Tailwind-Klassen (`slate`, Dunkel-Tönungen) auf helle Stufen. Build und 55 Tests grün. Login-Seite im Browser geprüft; die Seiten nach dem Login noch nicht. |
| Pipeline-Bericht | Farben umgestellt, IBM Plex in `web/fonts/`, Schriftpfade geprüft. Nicht im Browser geprüft. |
| Plattform-Site | Hell- und Dunkelvariante umgestellt, Kettenfarben dokumentiert, IBM Plex in `assets/fonts/` und `docs/assets/fonts/`. `build.py` läuft durch. |

## Offen

- **Sichtprüfung:** Nach dem Login in ACTOR, in company-brain und in den übrigen company-mcp-Seiten fehlt eine Browser-Prüfung. Pipeline-Bericht ebenfalls.
- **Guards:** Außer ai-learning gibt es keinen automatischen Test, der Hex-Werte in Komponenten findet. Vorlage: `ai-learning/frontend/e2e/design-tokens.spec.ts`.
- **Namensangleichung:** Die Projekte haben unterschiedliche Variablennamen. Eine Vereinheitlichung wäre ein eigener Umbau und ist nicht geplant.

## Änderungen

Änderungen an Tokens erfolgen zuerst in `tokens.css`, danach in den Projekt-Kopien. Eine Abweichung in einem Projekt ist ein Fehler, sofern sie oben unter "Bewusste Abweichungen" steht.
