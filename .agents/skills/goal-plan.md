# Agent Skill: `goal-plan`

Use this adapter when a feature, bugfix, or scoped request should be turned into a durable goal document under `planning/goals/` before implementation begins.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/goal-plan/SKILL.md`](../../.shared/skills/goal-plan/SKILL.md).
- Produce or update a goal artifact under `planning/goals/` instead of leaving the plan only in chat.
- Make acceptance criteria, definition of done, blockers, and review gates explicit.

## Working Expectations

- Stay in planning mode unless the user explicitly switches to implementation.
- Keep the scope tight enough for one goal execution loop.
- Recommend `minimal-change` by default when the request does not justify broader structure.
