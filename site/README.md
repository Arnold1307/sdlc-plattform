# SDLC-Werkzeugkette: Übersichtsseite

Statische Website, die die Projekte der SDLC-Werkzeugkette erklärt: eine Übersicht mit dem Weg einer Anforderung, einem durchgehenden Beispiel, einer Kurzvorstellung je Projekt und einem Begriffslexikon, dazu eine Detailseite je Projekt mit Link auf das GitHub-Repo. Die neun Kommandozeilen-Werkzeuge stehen nur auf der Startseite (`TOOLS`). Private Repos (`PRIVATE`) werden nicht verlinkt.

Bis 12.12.2026 war das ein eigenes lokales Repo `sdlc-overview`. Seitdem liegt die Seite hier in `sdlc-plattform/site/`, weil sie dieselben Inhalte erklärt wie Produktkarte und Projektübersicht (WS-08 A-8).

Jede Detailseite ist in Schichten aufgebaut: zuerst „In einfachen Worten“ (Was ist das, welches Problem, für wen, ein Beispiel), dann Fähigkeiten, Zusammenspiel, Technik mit Schnellstart und ein ehrlicher Stand.

## Aufbau

| Datei | Inhalt |
|---|---|
| `content.py` | **Alle Texte**, die Ketten, der Weg, das Beispiel, die Begriffe und die Repo-Links. Inhalte werden nur hier geändert. |
| `build.py` | Erzeugt aus `content.py` die Seiten in `docs/`. Prüft vorher, dass jeder Verweis auf ein vorhandenes Projekt zeigt. |
| `assets/` | Stylesheet und Favicon, werden nach `docs/assets/` kopiert. |
| `docs/` | Erzeugte Website. Nicht von Hand bearbeiten. |

Keine Abhängigkeiten außer Python 3.11 oder neuer. Keine externen Schriften, Skripte oder Tracker: Die Seite lädt nichts von fremden Servern.

## Bauen und ansehen

```bash
cd site
python build.py
# dann site/docs/index.html im Browser öffnen
```

Nach jeder Änderung an `content.py` neu bauen und `site/docs/` mitcommitten. Ändert sich das Portfolio (Produktkarte, Katalog), die Texte hier im selben Zug nachziehen.

## Veröffentlichen

GitHub Pages kann nur den Wurzelordner oder `/docs` eines Branches ausliefern, nicht `site/docs`. Der Ordner `docs/` von sdlc-plattform enthält bereits Projektdokumentation. Für eine Veröffentlichung gibt es zwei Wege:

1. Ein Pages-Workflow, der `python site/build.py` ausführt und `site/docs` als Pages-Artefakt hochlädt (kostet Actions-Minuten bei jedem Lauf).
2. `site/docs` von Hand auf einen eigenen Branch `gh-pages` legen und diesen Branch als Quelle wählen.

Eingerichtet ist seit 22.12.2026 ein Pages-Workflow (`.github/workflows/pages.yml`), der das eingecheckte `site/docs` hochlädt.

## Repo-Links ändern

Jedes Projekt hat in `content.py` das Feld `repo`. Wird ein Repo umbenannt, reicht eine Änderung dort und ein neuer Build.
