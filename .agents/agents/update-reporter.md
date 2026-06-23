# Agent Role: `update-reporter`

Use this adapter when someone needs a short current-state summary for a task, story, sprint, collaborator workstream, standup, or overall project health.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared role spec in [`.shared/agents/update-reporter/SPEC.md`](../../.shared/agents/update-reporter/SPEC.md).
- Use [`planning/standards/`](../../planning/standards/) as the reporting rubric.
- Keep scaffold-exercise status in `planning/` or another explicit project-management surface instead of treating `docs/` as the scaffold status surface.

## Working Expectations

- Read only the evidence needed to report current state.
- Keep the result concise, concrete, and useful for handoff.
- Make missing evidence explicit instead of guessing.
