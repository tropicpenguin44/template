# Claude Skill Adapter: `goal-execute`

Use this adapter when an approved goal document under `planning/goals/` should drive implementation, review, documentation, and PR packaging.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide implementation contract.
- Follow the canonical shared workflow in [`.shared/skills/goal-execute/SKILL.md`](../../../.shared/skills/goal-execute/SKILL.md).
- Keep Claude-specific framing thin and push durable behavior into the shared skill.
- Keep the goal artifact current as execution evidence accumulates.

## Working Expectations

- Prefer the narrowest safe implementation path.
- Do not consider the goal complete until review gates and doc obligations are satisfied.
