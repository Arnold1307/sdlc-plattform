# Agent instructions

Read [the engineering guide](docs/engineering-guide.md), [README](README.md), [Introduction](INTRODUCTION.md), and the affected spec/ADR/task/contract before changing this repository.

- Distinguish proposals, accepted decisions, tracked work, implemented artifacts, and production operation.
- Preserve ownership boundaries and sequence across the SDLC component chain.
- Update affected specs, ADRs, tasks, event contracts, and local checks together.
- Do not infer a running service or production account from directory presence.
- Run relevant documented checks and `git diff --check`; for docs-only edits verify links.

Use the [documentation skill](.agents/skills/documentation-maintenance/SKILL.md) and [read-only reviewer](.agents/agents/documentation-reviewer.md) for documentation changes. For implementation, use the [implementation workflow](.agents/skills/implementation-workflow/SKILL.md); for verification-only work, use the [verification workflow](.agents/skills/verification-workflow/SKILL.md).

## Agents and skills for this code

Read the matching file before you start. The files in `.claude/` are Claude Code-specific; `.agents/` contains workspace-level skills and agent instructions.

| File | Use for |
|---|---|
| [`implementation-workflow`](.agents/skills/implementation-workflow/SKILL.md) | Skill: Angeforderte Funktion oder Fehlerbehebung umsetzen |
| [`verification-workflow`](.agents/skills/verification-workflow/SKILL.md) | Skill: Akzeptanzkriterien und Prüfbelege verifizieren |
| [`implementation-agent`](.agents/agents/implementation-agent.md) | Agent: Beauftragte Implementierung samt Regressionstests ausführen |
| [`implementation-reviewer`](.agents/agents/implementation-reviewer.md) | Agent: Codeänderungen read-only auf konkrete Fehler prüfen |
| [`documentation-reviewer`](.agents/agents/documentation-reviewer.md) | Agent: Dokumentationsänderungen read-only auf Status, Quellen und Konsistenz prüfen |
| [`plattform-golden-path`](.claude/skills/plattform-golden-path/SKILL.md) | Skill: Golden Path oder Ketten-Demo starten, erweitern oder reparieren |
| [`plattform-workflow`](.claude/skills/plattform-workflow/SKILL.md) | Skill: Wiederverwendbaren GitHub-Workflow ändern |
| [`plattform-register`](.claude/skills/plattform-register/SKILL.md) | Skill: Zentrale Übersichten pflegen |
| [`plattform-lieferketten-reviewer`](.claude/agents/plattform-lieferketten-reviewer.md) | Agent: Prüft Workflows, Deploy, Compose und Beobachtung der Plattform auf Lieferketten- und Freigabelücken |
