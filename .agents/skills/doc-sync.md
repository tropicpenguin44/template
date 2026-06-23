# Agent Skill: `doc-sync`

Use this adapter when a change may have affected behavior, setup, workflow, or architecture and durable docs need to be checked for drift before the task is considered complete.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide documentation contract.
- Follow the canonical shared workflow in [`.shared/skills/doc-sync/SKILL.md`](../../.shared/skills/doc-sync/SKILL.md).
- Check authoritative docs first and keep updates scoped to the smallest surfaces that restore alignment.
- Make intentional no-doc-change decisions explicit when the current docs remain correct.

## Working Expectations

- Inspect the changed areas plus the authoritative docs that describe them.
- Update docs, plans, or ADR-linked surfaces when needed.
- Call out follow-up documentation risk clearly if anything is deferred.
