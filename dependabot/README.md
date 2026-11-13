# Dependabot-Vorlage (WS-12 T7, A-6)

`dependabot.yml` ist die zentrale Vorlage für alle Repos. Sie wird **nicht** automatisch oder im
Rahmen dieses Repos in die anderen Repos kopiert. Die Übernahme je Repo ist ein eigener Schritt,
der erst nach Freigabe durch den Nutzer erfolgt.

## Inhalt der Vorlage

- Ökosysteme: `github-actions`, `npm`, `maven`, `pip`. Weitere (z. B. `docker`, `gradle`) bei Bedarf ergänzen.
- Zeitplan: wöchentlich, montags 06:00 (Europe/Berlin).
- Gruppierung: je Ökosystem eine Gruppe mit `patterns: ["*"]`, also höchstens ein Sammel-PR pro Ökosystem und Lauf.
- `directory` ist eine Platzhalterangabe (`/frontend`, `/backend`). Sie muss je Repo passen.

## Übernahme je Repo

1. Im Ziel-Repo die Datei `.github/dependabot.yml` anlegen. Kopie des Inhalts, kein Symlink.
2. Nicht vorkommende Ökosysteme entfernen. Pro Ökosystem prüfen, wo die Manifestdatei liegt
   (`package.json`, `pom.xml`, `requirements.txt` oder `pyproject.toml`, `.github/workflows/`),
   und `directory` darauf setzen.
3. Monorepo mit mehreren Ökosystem-Pfaden: je Pfad einen eigenen Eintrag mit eigener Gruppe
   (Gruppennamen müssen eindeutig sein).
4. Committen und pushen, sobald die Freigabe für das Repo vorliegt.
5. Prüfen: In den Repo-Einstellungen sind Dependabot-Versionsupdates aktiv. Konfigurationsfehler
   zeigt Dependabot im Repo an (Insights > Dependency graph > Dependabot). Der erste Lauf
   erscheint als PR.

## Vorgaben für die Übernahme

- Die Datei enthält keine Geheimnisse und keine Repo-spezifischen Zugangsdaten.
- Bei Abweichung vom Zeitplan oder von der Gruppierung die Abweichung im Repo begründen,
  nicht in der zentralen Vorlage.
- Renovate ist die Alternative aus A-6. Die Vorlage hier nutzt Dependabot. Ein Repo nutzt entweder
  Dependabot oder Renovate, nicht beides.

## Offen

- Repo-spezifische Pfade und Ökosysteme sind nicht erfasst; die Übernahme je Repo steht aus.
- Ob die Wahl Dependabot oder Renovate endgültig ist, ist nicht entschieden.
