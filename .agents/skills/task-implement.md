# Agent Skill: `task-implement`

Use this adapter when one scoped planned task has been selected for execution and the goal, scope, and acceptance criteria are already defined.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide implementation contract.
- Follow the canonical shared workflow in [`.shared/skills/task-implement/SKILL.md`](../../.shared/skills/task-implement/SKILL.md).
- Keep the change bounded to one task and one reviewable unit of work.
- Include in-scope follow-on updates such as focused tests or doc changes when they are required to finish the task cleanly.

## Working Expectations

- Inspect the relevant code, tests, docs, and planning artifacts before editing.
- Prefer the smallest reversible change that satisfies the task.
- Run the smallest meaningful verification first and report any gaps clearly.
