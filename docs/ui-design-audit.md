# UI-Design-Prüfung der SDLC-Projekte

## Umfang

Geprüft wurden die im Workspace gefundenen, ausgelieferten Nutzeroberflächen:
ACTOR (Electron), ai-learning, company-brain, company-mcp, SpecLab, die
generierte SDLC-Projektübersicht und der Offline-Review-Viewer in Pipeline.
Die übrigen geprüften Repositories enthalten nach aktuellem Stand Services,
CLI-Werkzeuge, Verträge oder Dokumentation; ein weiteres ausgeliefertes UI
wurde nicht bestätigt.

Die Prüfung erfolgte auf Quellcode-, Routen- und Komponentenebene. Sie ist
keine formale WCAG-Konformitätsbewertung und ersetzt weder Nutzertests noch
eine manuelle Kontrastmessung jeder dynamischen Ansicht.

## Bewertungsmaßstab

- **Verständlichkeit:** Bezeichnungen verwenden die Sprache der Nutzenden;
  Seiten erklären ihren Zweck und die wichtigsten nächsten Schritte.
- **Konsistenz und Kontrolle:** Wiederkehrende Hilfe ist an derselben Stelle
  erreichbar; Dialoge haben einen klaren Schließweg und unerwartetes Verhalten
  wird vermieden.
- **Barrierefreiheit:** Interaktive Hilfe ist per Tastatur nutzbar, hat einen
  sichtbaren Fokus und ausreichend große Ziele. Die Implementierung zielt auf
  44 × 44 CSS-Pixel für die neuen Hilfekontrollen; WCAG 2.2 AA verlangt für
  Targets mindestens 24 × 24 CSS-Pixel oder ausreichenden Abstand.
- **Visuelle Kontinuität:** Vorhandene Produktfarben und Komponenten wurden
  beibehalten, statt allen Anwendungen ein unpassendes Einheitsthema
  aufzuzwingen.

Diese Kriterien orientieren sich an den [10 Usability-Heuristiken der
Nielsen Norman Group](https://www.nngroup.com/articles/ten-usability-heuristics/)
und an [WCAG 2.2: Kontrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html),
[sichtbarer Tastaturfokus](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
und [Mindestgröße von Zielen](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
Für modale Hilfedialoge wurde das [WAI-ARIA-Dialogmuster](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
als Verhaltensreferenz verwendet: Fokus hinein und zurück, begrenzte Tab-Reihenfolge,
Escape und ein sichtbarer Schließen-Button.

## Umsetzung je Oberfläche

| Oberfläche | Ergebnis |
|---|---|
| ACTOR | Seitenspezifische Hilfe im Fenstertitel für die Hauptbereiche. Setup, Ersteinrichtung, Login, Team-Onboarding und Einladungsannahme erhielten ebenfalls Hilfe; diese Screens lagen zuvor außerhalb des gerouteten Layouts. Der Dialog verwendet die vorhandenen Design-Tokens. |
| ai-learning | Hilfe für die gerouteten Seiten einschließlich Login; Erläuterungen nennen den Zweck der Ansicht und die nächsten Schritte. |
| company-brain | Hilfe an der gemeinsamen Shell für die Produktbereiche; bestehende React- und Farbkonventionen bleiben erhalten. |
| company-mcp | Hilfe in Navigation und Login; vorhandene Angular-Komponenten und Oberflächenfarben bleiben erhalten. |
| SpecLab | Seiteninformationen für die gerouteten Produktansichten einschließlich Login. |
| SDLC-Projektübersicht | Hilfeabdeckung für alle neun generierten Projektseiten; der Build prüft, dass jede Seite Hilfetext enthält. |
| Pipeline-Review-Viewer | Hilfe erläutert Import von Prüfstand-JSON/SARIF, Filter, Befundbelege und lokalen Feedback-Export. |

Die Anwendungen behalten unterschiedliche visuelle Identitäten. Vereinheitlicht
wurde vor allem die Auffindbarkeit und Bedienung der Hilfe, nicht das Branding
oder die Informationsarchitektur der jeweiligen Produkte.

## Validierung

- ACTOR: 68 Frontend-Tests bestanden; Electron-Frontend-Build erfolgreich.
- ai-learning: 9 Frontend-Tests bestanden; Build erfolgreich.
- company-brain: 6 fokussierte Help-/Shell-Tests bestanden; Build inklusive
  TypeScript erfolgreich.
- company-mcp: 21 Frontend-Tests bestanden; Produktionsbuild erfolgreich.
- SpecLab: 3 fokussierte Tests sowie Typecheck und Build erfolgreich.
- Pipeline: 13 Frontend-Vertragstests bestanden; kein separater Web-Build ist
  konfiguriert.
- SDLC-Projektübersicht: Build- und Markup-Prüfung für alle neun Seiten
  erfolgreich; kein separates UI-Testframework vorhanden.

## Verbleibende Prüfung

Die automatischen Builds prüfen Routen-/Hilfetext-Abdeckung und
Komponentenverhalten, aber nicht das tatsächliche Kontrastverhältnis jeder
Farbe in jedem Zustand. Vor einer formalen Barrierefreiheitsfreigabe sind
manuelle Kontrastmessungen, Browserprüfung bei schmalen Viewports sowie
Nutzertests mit Tastatur und Screenreader erforderlich.
