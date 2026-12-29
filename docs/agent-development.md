# Agenten und Skills für Entwicklung

Diese Dateien bieten einen gemeinsamen Arbeitsrahmen für die SDLC-Repositories. Sie ersetzen weder die `AGENTS.md`-Datei noch produktspezifische Specs, ADRs oder lokale Prüfanweisungen. Gearbeitet wird immer im Repository, das die jeweilige Implementierung besitzt.

## Empfohlener Ablauf

1. Anforderungen, Nicht-Ziele und Akzeptanzbelege bestimmen; lokale Anweisungen und Arbeitsbaum prüfen.
2. Vorhandene Umsetzung und Tests bis zur zuständigen Schicht verfolgen.
3. Eng umrissen implementieren und Regressionstests ergänzen.
4. Direkte Dokumentations- und Vertragsänderungen mitziehen.
5. Engste relevante Prüfung und anschließend den passenden dokumentierten Gate ausführen.
6. Änderungen und Prüfergebnisse mit nicht verifizierten Bereichen übergeben.

## Skills

| Skill | Verwenden für |
|---|---|
| [Implementierungsablauf](../.agents/skills/implementation-workflow/SKILL.md) | Neue oder geänderte Funktion, Fehlerbehebung und angeforderte Verhaltensänderung |
| [Verifikationsablauf](../.agents/skills/verification-workflow/SKILL.md) | Akzeptanzkriterien, Tests, Builds und Aussagen über Release- oder Betriebsnachweise prüfen |
| [Dokumentationspflege](../.agents/skills/documentation-maintenance/SKILL.md) | Specs, ADRs, Aufgaben, Verträge und Statusdokumentation ändern |

## Agenten

| Agent | Rolle |
|---|---|
| [Implementierungsagent](../.agents/agents/implementation-agent.md) | Führt eine beauftragte Codeänderung samt Regressionstests und direkter Doku-Updates aus |
| [Implementierungs-Reviewer](../.agents/agents/implementation-reviewer.md) | Prüft einen Diff read-only auf konkrete Verhaltens-, Kompatibilitäts- und Testfehler |
| [Dokumentations-Reviewer](../.agents/agents/documentation-reviewer.md) | Prüft Statusdisziplin, SDLC-Zuständigkeiten, Quellbelege und Dokumentationslinks |

Implementierung und Review sind getrennte Rollen: Reviewer ändern nichts; Implementierer prüfen ihre Änderung selbst, können aber eine unabhängige Prüfung nicht als erfolgt ausgeben. Kein Agent darf ungefragt Commits, Pushes, Merges, Branch-Löschungen oder Änderungen an Schutzregeln vornehmen.
