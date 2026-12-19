# Dependabot-Vorlage (WS-12 T7, A-6)

`dependabot.yml` bleibt die zentrale Vorlage. Repo-spezifische Konfigurationen wurden auf Basis
der vorhandenen Manifeste und Dockerfiles für alle Code-Repositories angelegt.

## Inhalt der Vorlage

- Ökosysteme: `github-actions`, `npm`, `maven`, `pip`. Weitere (z. B. `docker`, `gradle`) bei Bedarf ergänzen.
- Zeitplan: wöchentlich, montags 06:00 (Europe/Berlin).
- Gruppierung: je Ökosystem eine Gruppe mit `patterns: ["*"]`, also höchstens ein Sammel-PR pro Ökosystem und Lauf.
- `directory` ist eine Platzhalterangabe (`/frontend`, `/backend`). Sie muss je Repo passen.

## Abgedeckte Repositories

`ACTOR`, `ai-learning`, `company-brain`, `company-mcp`, `ReleaseProof`, `Pipeline`, `SpecLab`,
`sdlc-contracts` und `sdlc-plattform`. Die Pfade in jeder Datei entsprechen den lokalen
Manifests; Docker-Einträge zeigen auf Verzeichnisse mit Dockerfiles.

Dependabot muss in den Repo-Einstellungen für Versionsupdates aktiviert sein. Konfigurationsfehler
und der erste Lauf sind unter Insights > Dependency graph > Dependabot sichtbar.

## Vorgaben für die Übernahme

- Die Datei enthält keine Geheimnisse und keine Repo-spezifischen Zugangsdaten.
- Bei Abweichung vom Zeitplan oder von der Gruppierung die Abweichung im Repo begründen,
  nicht in der zentralen Vorlage.
- Renovate ist die Alternative aus A-6. Die Vorlage hier nutzt Dependabot. Ein Repo nutzt entweder
  Dependabot oder Renovate, nicht beides.

## Offen

- Ob die Wahl Dependabot oder Renovate endgültig ist, ist nicht entschieden.
- Die GitHub-Einstellungen zur Aktivierung der Dependabot-Versionsupdates wurden nicht automatisch
  geändert.
