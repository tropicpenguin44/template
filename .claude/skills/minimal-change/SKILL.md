---
name: minimal-change
description: Implement one scoped change with a strong bias toward the smallest correct solution and the narrowest defensible diff.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Bash
  - Edit
  - MultiEdit
  - Write
---

# Claude Skill: `minimal-change`

Use this wrapper when a single task or bug fix should be implemented leanly and over-engineering is the main concern.

## Claude Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide operating contract.
- Follow the canonical shared workflow in [`.shared/skills/minimal-change/SKILL.md`](../../../.shared/skills/minimal-change/SKILL.md).
- Read the affected flow first, then choose the smallest correct change.
- Prefer repo-local reuse, built-ins, and native platform behavior before new abstractions or dependencies.

## Tool Permissions

- Read existing code, tests, docs, and planning artifacts before editing.
- Use edit tools for the smallest reversible change that satisfies the task.
- Use `Bash` for targeted repo inspection and focused verification only.
