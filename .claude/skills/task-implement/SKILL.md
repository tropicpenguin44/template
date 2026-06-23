---
name: task-implement
description: Implement one scoped planned task end-to-end, including targeted verification and any in-scope docs updates.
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

# Claude Skill: `task-implement`

Use this wrapper when a single planned task is selected for execution and the goal, scope, and acceptance criteria are already defined.

## Claude Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide operating contract.
- Follow the canonical shared workflow in [`.shared/skills/task-implement/SKILL.md`](../../../.shared/skills/task-implement/SKILL.md).
- Keep the change bounded to one task, one reviewable unit of work, and one verification slice at a time.
- Include required follow-on updates that belong inside the same task scope, such as focused tests or docs, but avoid drifting into adjacent tasks.

## Tool Permissions

- Read existing code, docs, tests, and planning artifacts before editing.
- Use edit tools for the smallest reversible change that satisfies the task.
- Use `Bash` for targeted verification and repo inspection, not broad unrelated cleanup.
