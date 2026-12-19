# Agent instructions

Read [the engineering guide](docs/engineering-guide.md), [README](README.md), [Introduction](INTRODUCTION.md), and the affected spec/ADR/task/contract before changing this repository.

- Distinguish proposals, accepted decisions, tracked work, implemented artifacts, and production operation.
- Preserve ownership boundaries and sequence across the SDLC component chain.
- Update affected specs, ADRs, tasks, event contracts, and local checks together.
- Do not infer a running service or production account from directory presence.
- Run relevant documented checks and `git diff --check`; for docs-only edits verify links.

Use the [documentation skill](.agents/skills/documentation-maintenance/SKILL.md) and [read-only reviewer](.agents/agents/documentation-reviewer.md) for documentation changes.

