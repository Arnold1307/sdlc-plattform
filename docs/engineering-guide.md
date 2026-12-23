# SDLC-Plattform: Engineering- und Dokumentationsleitfaden

## Zweck und aktueller Stand

Dieses Repository bündelt Zielbild, Spezifikationen, Aufgaben und Betriebs-/Integrationsartefakte für die SDLC-Kette. Es ist nicht mit einem einzelnen deploybaren Produkt gleichzusetzen: README und die Dokumente unterscheiden Plan, Entscheidungen, Aufgaben und vorhandene Harnesses/Skripte. Implementierungsstatus ist für jede Komponente separat anhand ihrer Quelle zu prüfen.

## Dokumentationslandkarte

- [README](../README.md) beschreibt Zielbild, Arbeitsbereiche, Reihenfolge und Entscheidungen.
- [Introduction](../INTRODUCTION.md) gibt die Orientierung und verlinkt den lokalen Prüfungsumfang.
- [`specs/`](../specs/) und [`design/`](../design/) enthalten Anforderungen und Entwurfsdokumente.
- [`adr/`](../adr/) hält Architekturentscheidungen fest; Entscheidungen nicht rückwirkend als aktuelle Annahme ausgeben.
- [`tasks/`](../tasks/) beschreibt Arbeitspakete und ihren Status.
- [`docs/`](./) enthält SDLC-Kette, Event-Registry, Dienstidentitäten und Betriebsproben.
- [`templates/`](../templates/), [`golden-path/`](../golden-path/), [`harnesses/`](../harnesses/) und [`scripts/`](../scripts/) enthalten wiederverwendbare Vorlagen bzw. Prüfwerkzeuge.
- [`deploy/`](../deploy/) und [`observability/`](../observability/) sind gesondert auf Laufzeit-/Umsetzungsstatus zu prüfen; ihre Existenz allein beweist keinen produktiven Betrieb.

## Änderungsablauf

1. Zuerst klären, ob eine Änderung Vision, Spezifikation, Architekturentscheidung, Aufgabe, Vertrag oder ausführbares Prüfartefakt betrifft.
2. Die zuständigen Komponenten und Reihenfolge der Kette in [`docs/sdlc-kette.md`](sdlc-kette.md) sowie im zugehörigen Vertrag identifizieren.
3. Bei beschlossener Änderung eine ADR/Spec/Task und betroffene Verträge konsistent aktualisieren; offene Vorschläge als solche markieren.
4. Keine Deployments, Services, Nutzerkonten oder Produktionsmetriken aus einer Verzeichnisstruktur ableiten.
5. Die in README/Introduction genannten lokalen Prüfungen ausführen, sofern ausführbare Artefakte betroffen sind; sonst Markdown-Links und `git diff --check` prüfen.

## Entscheidungs- und Statusdisziplin

Jeder Anspruch über den aktuellen Zustand braucht einen Quellbeleg oder einen benannten Entscheidungs-/Taskstatus. Historische bzw. verworfene Optionen bleiben als solche kenntlich. Änderungsnotizen in README, Specs, ADRs und Aufgaben dürfen sich nicht widersprechen.

## Git-Historie und Pull Requests

Der [Leitfaden](git-historienbereinigung.md) und die lokale
[Checkliste](../.agents/skills/git-historienbereinigung/SKILL.md) beschreiben Freigabe,
Sicherung, Prüfung, Schutzregeln und die Grenzen von GitHub-PR-Referenzen.
