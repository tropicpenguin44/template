---
name: adr
description: Create or update an Architecture Decision Record when a change introduces or alters a meaningful architectural decision, including the check for whether one is warranted.
---

# Skill: `adr` (Codex adapter)

Use this skill when a change introduces or alters an architectural decision and the repo needs a durable ADR artifact plus linked documentation updates.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract for documentation, ADRs, and review readiness.
- Follow the canonical shared workflow in [`.shared/skills/adr/SKILL.md`](../../../.shared/skills/adr/SKILL.md).
- Confirm an ADR is actually required (policy: `.shared/standards/adr-policy.md`) before drafting one; reuse or update an existing ADR when the decision boundary already exists.
- Link the related story, PR, and impacted docs when the ADR is created or updated.
