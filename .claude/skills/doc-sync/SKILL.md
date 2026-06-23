---
name: doc-sync
description: Check documentation drift after a change, update the authoritative docs, and record when no doc changes were needed.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Edit
  - MultiEdit
  - Write
---

# Claude Skill: `doc-sync`

Use this wrapper when a change may have affected behavior, setup, workflow, architecture, or contributor expectations and docs status needs to be explicit.

## Claude Runtime Notes

- Use [AGENTS.md](../../../AGENTS.md) for the repo-wide documentation expectation.
- Follow the canonical shared workflow in [`.shared/skills/doc-sync/SKILL.md`](../../../.shared/skills/doc-sync/SKILL.md).
- Check authoritative documentation surfaces before editing convenience copies.
- Record whether docs were updated, intentionally skipped, or deferred with risk notes.

## Tool Permissions

- Read the changed areas plus the likely docs named by the shared documentation hygiene guidance.
- Use edit tools for the smallest doc updates needed to restore alignment.
- Keep changes scoped to docs, plans, and closely related text artifacts.
