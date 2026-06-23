# Agent Skill: `goal-execute`

Use this adapter when an approved goal document under `planning/goals/` should drive the implementation loop from coding through review, docs, and PR packaging.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide implementation and verification contract.
- Follow the canonical shared workflow in [`.shared/skills/goal-execute/SKILL.md`](../../.shared/skills/goal-execute/SKILL.md).
- Keep the goal document current as execution evidence accumulates.
- Do not consider the goal complete until `code-reviewer` and `complexity-reviewer` gates are addressed.

## Working Expectations

- Prefer the narrowest safe implementation path.
- Keep scope bounded by the goal document.
- End with verification evidence, doc status, commit-message draft, and PR body draft.
