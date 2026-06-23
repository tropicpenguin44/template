# Agent Skill: `adr`

Use this adapter when a change introduces or alters an architectural decision and the repo needs a durable ADR artifact plus linked documentation updates.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide contract for documentation, ADRs, and review readiness.
- Follow the canonical shared workflow in [`.shared/skills/adr/SKILL.md`](../../.shared/skills/adr/SKILL.md).
- Start from the ADR policy and update the smallest related architecture or runbook docs needed to keep the decision discoverable.
- Keep long-lived architectural rationale in shared docs and ADR artifacts rather than in this adapter.

## Working Expectations

- Confirm that an ADR is actually required before drafting one.
- Reuse or update an existing ADR when the decision boundary already exists.
- Link the related story, PR, and impacted docs when the ADR is created or updated.
