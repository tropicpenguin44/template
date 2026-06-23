# Agent Skill: `review-ready`

Use this adapter when a scoped change is implemented and needs a readiness pass before handoff, review, or PR packaging.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide contract for verification and output discipline.
- Follow the canonical shared workflow in [`.shared/skills/review-ready/SKILL.md`](../../.shared/skills/review-ready/SKILL.md).
- Keep this wrapper focused on readiness checks, not broad new implementation work.
- Use the shared templates and standards rather than inventing a runtime-only checklist.

## Working Expectations

- Confirm acceptance criteria, changed files, verification, and doc impact.
- Call out unresolved risks, missing checks, or follow-up items explicitly.
- Prefer concise, reviewer-friendly reporting over raw command output.
