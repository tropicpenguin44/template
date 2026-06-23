# Agent Skill: `architecture-decision-check`

Use this adapter when a task, branch, or PR may cross an architectural boundary and the repo needs a lightweight ADR decision before implementation or review moves on.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the baseline for architecture, documentation, and PR-readiness expectations.
- Follow the canonical shared workflow in [`.shared/skills/architecture-decision-check/SKILL.md`](../../.shared/skills/architecture-decision-check/SKILL.md).
- Keep the result concise: no ADR needed, update an ADR, or create a new ADR.
- Identify the companion docs that should move with the decision instead of expanding this adapter into a full ADR workflow.

## Working Expectations

- Restate the scoped change before judging ADR impact.
- Use the shared ADR policy as the trigger rubric.
- Record a short rationale even when the answer is that no ADR is needed.
