---
name: sdlc-plattform-documentation-maintenance
description: Use when updating SDLC platform specs, architecture decisions, tasks, event registry, templates, or status documentation.
---

# SDLC-Plattform documentation maintenance

Read [the engineering guide](../../../docs/engineering-guide.md), the relevant README section, and the affected spec/ADR/task/contract.

## Workflow

1. Classify the change as proposal, accepted decision, tracked task, implemented artifact, or production status.
2. Identify upstream/downstream ownership and sequence in `docs/sdlc-kette.md`.
3. Update all affected specs, ADRs, tasks, and event/identity contracts; preserve IDs and decision history.
4. Do not infer runtime behavior from `deploy/`, `observability/`, or harness files; verify scripts and outputs directly.
5. Run relevant documented checks for executable artifacts. For docs-only changes, validate links and `git diff --check`.

