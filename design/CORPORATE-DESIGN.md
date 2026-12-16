# SDLC Corporate Design

Gemeinsame Gestaltung für alle Oberflächen der SDLC-Plattform (ai-learning, SpecLab, company-brain, company-mcp, ACTOR, Pipeline-Bericht, Plattform-Site).

## Grundsätze

- **Eine Quelle:** [tokens.css](tokens.css) ist die verbindliche Liste der Werte. Jedes Projekt übernimmt sie in seine Theme-Datei.
- **Nur Variablen:** Komponenten verwenden `var(--color-…)`, nie harte Hex-Werte. Ausnahmen sind dokumentiert (z. B. Diagrammfarben).
- **Hell als Standard:** Helle Flächen, dunkler Text, Markenblau für Aktionen.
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

Kontrast: Fließtext erreicht mindestens 4,5:1 auf der Seitenfläche. Text auf Status- und Markenflächen verwendet die Textvarianten (`-text`) oder `--color-on-primary`.

## Typografie

- Schrift: **IBM Plex Sans** (Fließtext, Überschriften) und **IBM Plex Mono** (Code, IDs).
- Größen: `--text-xs` (12 px) bis `--text-2xl` (32 px), Grundgröße 16 px.
- Einbindung: lokal ausliefern, keine Schriftdienste von Drittanbietern. Die Projekte nutzen `@fontsource/ibm-plex-*` bzw. `@font-face` mit Dateien aus dem eigenen Projekt.

## Form

- Radius: `--radius-md` (8 px) für Felder und Buttons, `--radius-lg` (12 px) für Karten und Dialoge.
- Abstände im 8-pt-Raster (`--sp-1` = 8 px).
- Schatten: `--shadow-sm`, `--shadow-md`, `--shadow-lg`, jeweils hell.

## Fokus und Barrierefreiheit

- Sichtbarer Fokusring überall: 3 px, Farbe `--color-border-focus`.
- Bewegung respektiert `prefers-reduced-motion`.
- Mindestziel für Klick- und Tippflächen: 40 px.

## Übernahme in den Projekten

| Projekt | Theme-Datei | Stand |
|---|---|---|
| ai-learning | `frontend/src/styles.scss` | Token-Werte hell umgestellt; dunkle Overlays ersetzt. Build und 418 Unit-Tests grün. |
| SpecLab | `frontend/src/index.css` | Token-Werte hell, IBM Plex lokal (`@fontsource`). Lint, 238 Tests, Build grün. |
| company-brain | `frontend/src/shared/tokens.css` | Token-Werte, IBM Plex lokal; Komponenten-Literale in `index.css` auf Tokens umgestellt. Build grün. |
| company-mcp | `frontend/apps/admin/src/styles.scss` | `--tpr-*`-Werte umgestellt, IBM Plex lokal; undefinierte Variablen-Fallbacks auf Tokens gebogen; Komponenten-Literale ersetzt. Lint, Tests, Build grün. Login und Dashboard im Browser geprüft. |
| ACTOR | `frontend/src/renderer/src/index.css` | `@theme` hell, IBM Plex lokal; dunkle Tailwind-Klassen (`slate`, Dunkel-Tönungen) auf helle Stufen umgestellt. Build und 55 Tests grün. Visuell nicht geprüft. |
| Pipeline-Bericht | `web/styles.css` | Farben umgestellt, IBM Plex in `web/fonts/`. |
| Plattform-Site | `assets/style.css` | Hell- und Dunkelvariante umgestellt, Kettenfarben dokumentiert, IBM Plex in `assets/fonts/`. Generator läuft. |

**Offen (Komponenten-Ebene):** In company-mcp, company-brain und ACTOR sind die Literale auf Tokens umgestellt. Bewusst als Literal belassen: Spaltenfarben der Agenten in ACTOR, Weiß auf farbigen Balken und Akzent-Buttons, Overlays. Der Guard `ai-learning/frontend/e2e/design-tokens.spec.ts` ist das Vorbild für einen Guard in den übrigen Projekten. Noch kein Guard eingerichtet.
**Offen (Sichtprüfung):** company-mcp (Login und Dashboard) ist im Browser geprüft. ACTOR, company-brain und die übrigen Seiten von company-mcp sind nicht visuell kontrolliert.

## Änderungen

Änderungen an Tokens erfolgen zuerst in `tokens.css`, danach in den Projekt-Kopien. Eine Abweichung in einem Projekt ist ein Fehler, sofern sie nicht hier dokumentiert ist.
