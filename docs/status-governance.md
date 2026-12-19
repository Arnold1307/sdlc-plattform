# Statusnachweise im SDLC-Workspace

`PROJEKTSTATUS.md` ist die einzige führende Quelle für den aktuellen Umsetzungs- und
Abnahmestand. `PROJEKTUEBERSICHT.md`, `docs/sdlc-kette.md`, Projekt-README-Dateien
und ältere datierte Abschnitte beschreiben Architektur oder historische Stände; sie
ersetzen keinen aktuellen Statusnachweis.

## Regeln für Statusaussagen

- Jeder aktuelle Eintrag nennt den Prüfzeitpunkt und trennt lokale Tests, GitHub-CI,
  Laufzeitabnahme und produktive Messung.
- Lokale Testergebnisse enthalten Repository, ausgeführten Befehl und Ergebnis.
  Sie werden nicht als GitHub-CI oder Produktionsnachweis bezeichnet.
- Eine CI-Aussage enthält Workflow-/Run-Link oder Run-ID und den abgefragten Zustand.
  Wenn GitHub nicht live geprüft wurde, steht das ausdrücklich dabei.
- Ein Performancewert nennt Datensatzgröße, Abfrageparameter und Testumgebung.
  Lokale Testcontainer-Messungen sind keine Produktionsmessung.
- Repo- und Branch-Aussagen sind Momentaufnahmen. Für eine erneute Abnahme werden
  Branch, HEAD und Worktree-Zustand erneut geprüft.
- Frühere Stichtage bleiben als Historie erhalten und werden nicht stillschweigend
  als aktueller Projektstatus weitergeführt.

## Ereignisregister

`docs/event-registry.md` ist der Katalog der Ereignistypen. `scripts/event-registry-check.py`
prüft Tabellenstruktur, Fixture-Verweise, Ereignistypen und Payload-Schema-Dateien.
Ein grüner Registry-Check belegt weder, dass ein Sender in Produktion läuft, noch
dass ein Ereignis erfolgreich zugestellt wird. Diese Nachweise gehören in den
aktuellen Projektstatus und in die jeweilige Laufzeitabnahme.
