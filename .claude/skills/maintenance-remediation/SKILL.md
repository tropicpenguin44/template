---
name: maintenance-remediation
description: Perform behavior-preserving upkeep - dependency upgrades, security patches, deprecations, and version drift - contract-first. Baseline the suite, update incrementally, and prove nothing user-visible changed. Use when there is no defect to reproduce and no new outcome to deliver.
---

# Claude Skill Adapter: `maintenance-remediation`

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/maintenance-remediation/SKILL.md`](../../../.shared/skills/maintenance-remediation/SKILL.md) stage by stage; do not skip or reorder stages.
- Dispatch role agents from `.claude/agents/` so each stage runs on its configured model.
- Invoke as /maintenance-remediation with the driver (advisory, deprecation, dependency batch, or scheduled window). Policy rules: `.shared/standards/maintenance-policy.md`. No council; escalate per the skill's stop conditions.
