# Git-Historienbereinigung und Pull-Request-Referenzen

Dieser Leitfaden beschreibt ein manuelles Vorgehen, keine automatisch ausgeführte Bereinigung.
Eine Historienumschreibung ändert Commit- und gegebenenfalls Tag-IDs. Andere Klone, offene Pull
Requests und Automationen können dadurch beeinträchtigt werden.

## Vor der Bereinigung

1. Ziel, betroffene Repositories, Branches, Tags, Identitäten oder Daten und gewünschte
   Ersatzwerte festlegen. Arbeitsinhalt zu erhalten ist nicht dasselbe wie Commits zu löschen.
   Force-Push, mögliche Änderungen an Schutzregeln und deren Wiederherstellung ausdrücklich
   freigeben lassen. Repository- oder PR-Löschung benötigt eine gesonderte Entscheidung.
2. Bei Zugangsdaten zuerst den Anbieterzugang sperren beziehungsweise rotieren und die Nutzung
   prüfen. Werte nicht in Tickets, Ausgaben oder Dokumentation übernehmen. Historienbereinigung
   macht einen gültigen Schlüssel nicht ungültig.
3. Schreibzugriffe mit Beteiligten koordinieren. Uncommittete und noch nicht veröffentlichte
   Änderungen ermitteln und sichern. Aktuelle Remote-Refs, Schutzregeln, Archivstatus und
   betroffene PRs erfassen; fehlende Berechtigungen oder Prüfungen als Blocker behandeln.
4. Eine vollständige, wiederherstellbare Sicherung erstellen und prüfen, einschließlich der
   relevanten Referenzen und benötigten PR-Metadaten. Sicherungen können die zu entfernenden
   Daten enthalten und gehören zugriffsbeschränkt und nach Aufbewahrungsregel verwaltet.

## Umschreiben und prüfen

1. Nur in einem getrennten Klon arbeiten. Ein geeignetes Werkzeug wie `git-filter-repo`
   entsprechend dem tatsächlichen Ziel konfigurieren: Autor und Committer, Co-Author-Trailer,
   Nachrichten sowie bei Bedarf Tag-Metadaten oder Dateiinhalte sind getrennt zu prüfen.
   Für sensible Dateien und Werte die dafür vorgesehene Anleitung des Werkzeugs verwenden;
   nicht blind allgemeine Ersetzungsregeln auf kurze Testwerte anwenden.
2. Alle vorgesehenen Branches und Tags sowie die tatsächlich erreichbaren Objekte prüfen.
   Anzahl und Elternbeziehungen der Commits, Dateibäume der betroffenen Commits und Ref-Namen
   mit der Sicherung vergleichen. Absichtlich geänderte Dateiinhalte separat beurteilen.
   Signierte Commits und Tags können ihre Signaturen verlieren. Scanner-Ergebnisse beweisen
   allein keine vollständige Entfernung; auch Binärdateien und LFS gesondert beachten.
3. Den aktuellen Remote-Stand erneut mit dem gesicherten Stand vergleichen. Nur freigegebene
   Refs mit explizitem Lease gegen die erwarteten alten IDs aktualisieren; atomare Pushes
   verwenden, wenn der Server sie unterstützt. Bei Abweichung oder Fehler stoppen statt
   fremde Änderungen zu überschreiben.
4. Falls ausdrücklich genehmigt und nötig, Schutzregeln nur für die Dauer des Pushs ändern.
   Zuvor den vollständigen Ausgangszustand sichern; ihn auch bei Fehlern wiederherstellen und
   anschließend am Host prüfen. Archivierte Repositories ebenso nur nach Freigabe und mit
   anschließender Wiederherstellung ihres Archivstatus bearbeiten.
5. Remote-Branches und Tags nach dem Push unabhängig prüfen. Lokale Arbeitskopien und andere
   Klone nur nach Prüfung auf eigene Änderungen und Absprache auf den neuen Stand bringen;
   alte Historie nicht durch einen Merge oder Push wieder einführen. Forks und Sicherungen
   liegen außerhalb der Reichweite eines einzelnen Pushs.

## GitHub-PR-Referenzen und Contributor-Anzeige

- GitHub verwaltet `refs/pull/*`; sie lassen sich nicht mit einem normalen Push überschreiben.
  Alte Commits können darüber oder über bekannte Commit-IDs weiter erreichbar sein. PR-Texte,
  Kommentare und Reviews sind gesondert auf sensible Zitate zu prüfen.
- Bei nicht anderweitig entschärfbaren sensiblen Daten kann
  [GitHub Support](https://support.github.com/) um Prüfung gebeten werden. GitHub entscheidet
  über die Berechtigung und kann betroffene interne PR-Referenzen entfernen, ohne die
  Diskussionen zu löschen; alte PR-Diffs und Commits können dann nicht mehr angezeigt werden.
  Die [GitHub-Anleitung](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
  nennt benötigte Angaben wie Repository, Anzahl betroffener PRs und erste geänderte Commits.
  Keine geheimen Werte oder Commit-Inhalte an den Support senden.
- Die Contributor-API kann zwischengespeicherte Daten anzeigen. Eine alte Anzeige ist weder
  ein Beweis für einen noch betroffenen Branch noch ein Beweis für dessen Bereinigung.
  Commit-Metadaten und erreichbare Refs unabhängig prüfen und den Cache berücksichtigen.
- Eine Veröffentlichung erst nach Bewertung aller erreichbaren Refs, PR-Inhalte und Forks
  sowie nach bestätigter Sperrung betroffener Zugangsdaten entscheiden. Offene Risiken und
  nicht überprüfbare Kopien ausdrücklich benennen.
