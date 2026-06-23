---
name: adr
description: Create or update an Architecture Decision Record when a change introduces or alters a meaningful architectural decision.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Edit
  - MultiEdit
  - Write
---

# Claude Skill: `adr`

Use this wrapper when durable architectural rationale is needed beyond code comments or a PR summary.

## Claude Runtime Notes

- Use [AGENTS.md](../../../AGENTS.md) for the repo-wide workflow, documentation, and safety contract.
- Start from the ADR gate in [`.shared/standards/adr-policy.md`](../../../.shared/standards/adr-policy.md).
- Follow the canonical shared workflow in [`.shared/skills/adr/SKILL.md`](../../../.shared/skills/adr/SKILL.md).
- Update adjacent architecture or runbook docs when the accepted decision changes repo expectations.
- Keep architectural rationale in shared docs and ADR artifacts, not in this wrapper.

## Tool Permissions

- Read the affected code, docs, plans, and existing ADRs before drafting.
- Use edit tools only for ADR and closely related documentation surfaces.
- Avoid unrelated implementation changes while operating in ADR mode.
