# Claude Skill Adapter: `goal-plan`

Use this adapter when a feature, bugfix, or scoped request should become a durable goal document under `planning/goals/` before implementation starts.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/goal-plan/SKILL.md`](../../../.shared/skills/goal-plan/SKILL.md).
- Keep Claude-specific framing thin and push durable behavior into the shared skill.
- Produce or update the goal artifact instead of keeping the plan only in chat.
- When the goal contains a meaningful tradeoff, use `llm-council` and record the durable summary in the goal doc rather than a long transcript.

## Working Expectations

- Stay in planning mode unless the user explicitly switches to implementation.
- Make scope, review gates, and definition of done explicit.
