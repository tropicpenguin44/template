# Agent Skill: `minimal-change`

Use this adapter when one scoped task should be implemented with a strong preference for the smallest correct diff and the main risk is over-building.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide implementation contract.
- Follow the canonical shared workflow in [`.shared/skills/minimal-change/SKILL.md`](../../.shared/skills/minimal-change/SKILL.md).
- Keep the work scoped to one task or one bug fix and read the real code path before simplifying.
- Prefer existing repo patterns, built-ins, and native platform features before introducing new structure.

## Working Expectations

- Reuse before rewrite.
- Fix shared root cause instead of patching one named symptom when the code path is common.
- Report what was intentionally not built and why it stays out of scope for now.
