---
name: story-plan
description: Turn a user story or delivery request into an ordered repo-first implementation plan with task-sized work, acceptance criteria, and verification notes.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Bash
---

# Claude Skill: `story-plan`

Use this wrapper when the user asks to start, scope, or plan a story and the work is large enough to need multiple ordered tasks.

## Claude Runtime Notes

- Keep this wrapper thin and treat [AGENTS.md](../../../AGENTS.md) as the root contract.
- Use the canonical shared workflow in [`.shared/skills/story-plan/SKILL.md`](../../../.shared/skills/story-plan/SKILL.md).
- Prefer reading the smallest set of docs, plans, and code areas needed to define scoped tasks and acceptance criteria.
- Produce a concise story-plan artifact or update using the shared template structure instead of inventing a Claude-only format.

## Tool Permissions

- Read-only repo inspection is the default.
- Use `Bash` only for lightweight discovery or verification commands.
- Do not edit implementation files while using this planning skill unless the user explicitly changes from planning to execution.
