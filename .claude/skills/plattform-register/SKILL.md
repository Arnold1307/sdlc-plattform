---
name: plattform-register
description: "Zentrale Übersichten pflegen – catalog.yaml, ADR-Register, Ereignisregister, Produktseite unter site, neues Projekt aufnehmen, SLO und Runbook."
---

# Register und Seite

Quelle ändern, Erzeugtes neu bauen:

| Quelle | Danach |
|---|---|
| `catalog.yaml` | `python scripts/catalog-check.py` |
| `adr/` | `python scripts/adr-register.py` |
| `docs/event-registry.md` | `python scripts/event-registry-check.py` |
| `site/content.py` | `python site/build.py`, Ergebnis in `site/docs` mit committen |
| `observability/slo/` | `python observability/scripts/slo-rules.py`, Runbook dazu |

Ein neues Projekt braucht Katalogeintrag, Seite, Produktkarte und den Schutz aus `docs/repo-schutz.md`.

Aussagen über andere Repos am dortigen Code prüfen; „fertig“ nur mit Beleg. Fertig, wenn alle betroffenen Prüfungen grün sind und ein zweiter Bau keine Änderung erzeugt.
