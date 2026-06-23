# Agent Skill: `story-plan`

Use this adapter when a user story or delivery request needs to be turned into an ordered implementation plan with scoped tasks, acceptance criteria, and verification notes.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide operating contract.
- Follow the canonical shared workflow in [`.shared/skills/story-plan/SKILL.md`](../../.shared/skills/story-plan/SKILL.md).
- Read only the docs, plans, and code areas needed to define the story cleanly.
- Produce or update a concise planning artifact instead of inventing a runtime-specific format.

## Working Expectations

- Stay in planning mode unless the user explicitly switches to implementation.
- Make task boundaries and acceptance criteria explicit.
- Prefer repo-first discovery and lightweight verification commands.
