---
name: architecture-decision-check
description: Decide whether a task, branch, or PR needs a new ADR, an ADR update, or no architectural follow-up.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Bash
---

# Claude Skill: `architecture-decision-check`

Use this wrapper when work touches shared structure, contracts, integrations, storage, or security boundaries and the ADR requirement needs to be made explicit before review.

## Claude Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract for architecture and documentation expectations.
- Use the canonical shared workflow in [`.shared/skills/architecture-decision-check/SKILL.md`](../../../.shared/skills/architecture-decision-check/SKILL.md).
- Keep the outcome lightweight: no ADR needed, update an ADR, or create a new ADR.
- Point to the companion docs that should move with the ADR decision instead of drafting broad architectural prose in this wrapper.

## Tool Permissions

- Read the scoped task, relevant docs, and touched repo areas needed to judge ADR impact.
- Use `Bash` only for lightweight discovery of files, plans, or existing ADRs.
- Do not use this wrapper to implement code changes or write an ADR unless the workflow explicitly expands into that next step.
