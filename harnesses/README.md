# Harness-Katalog

`registry.json` ist der versionierte Katalog für die Harness-Übersicht in ACTOR.
`registry.schema.json` beschreibt das öffentliche Format. Ein Harness-Eintrag
beschreibt Fähigkeiten und Nachweise; er enthält absichtlich keine ausführbaren
Befehle oder Secrets.

## Nutzung in ACTOR

Im **Harness Hub** lassen sich bis zu drei Einträge anhand ihrer dokumentierten
Fähigkeiten vergleichen. Name, Beschreibung, Kategorie, Fähigkeiten, Sprachen,
Nachweise und Einschränkungen sind bearbeitbar. ACTOR schlägt Änderungen als
Branch und Pull Request vor; sie werden erst nach dem Merge wirksam.
Harnesses hinzufügen oder entfernen ist im Hub derzeit nicht möglich.

`id`, `runner` und `sourceUrl` sind schreibgeschützt. Dadurch kann der Katalog
keine beliebigen Codepfade starten oder umleiten. Runner-Implementierungen und
ausführbare Befehle bleiben in ihren jeweiligen Repositories.

## GitHub-Verbindungen und Berechtigungen

- Zum Lesen des Katalogs ist eine aktive GitHub-Verbindung zu
  `Arnold1307/sdlc-plattform` erforderlich.
- Für Katalogänderungen benötigt diese Verbindung Schreibzugriff auf Inhalte
  (`Contents: write`) und Pull Requests (`Pull requests: write`).
- Für die Laufhistorie von Prüfstand ist eine aktive Verbindung zum Repository
  `Arnold1307/Pipeline` mit `Actions: read` nötig.
- Für die Laufhistorie von Golden Path genügt eine Verbindung zu
  `Arnold1307/sdlc-plattform` mit `Actions: read`.

Die Verbindung muss im ausgewählten Team dem angemeldeten Benutzer gehören.
Tokens werden von ACTOR backendseitig verschlüsselt gespeichert und nicht an
den Renderer ausgegeben.

ACTOR zeigt für Prüfstand und Golden Path die letzten zehn GitHub-Actions-Läufe
und auf Abruf deren Jobs und Steps. Es werden nur Status- und Laufzeitmetadaten
angezeigt; Logs und Artefakte werden nicht geladen. ACTOR startet keine Workflows.

Fähigkeiten sind vergleichbare Merkmale, keine Qualitätsbewertung. Die in ACTOR
angezeigten Actions-Läufe sind CI-Läufe der Runner-Repositories und keine
gemeinsamen Tests derselben Ziel-Codebasis. Ein fairer Harness-Vergleich benötigt
für beide dasselbe Szenario, dieselbe Ziel-Codebasis und eine vergleichbare
Konfiguration. Daher ist die GitHub-Actions-Historie eine Statusübersicht, kein
Benchmark.
