---
name: maintenance-remediation
description: Perform behavior-preserving upkeep - dependency upgrades, security patches, deprecations, and version drift - contract-first. Baseline the suite, update incrementally, and prove nothing user-visible changed. Use when there is no defect to reproduce and no new outcome to deliver.
---

# Skill: `maintenance-remediation` (Codex adapter)

Perform behavior-preserving upkeep through the contract-first update loop.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/maintenance-remediation/SKILL.md`](../../../.shared/skills/maintenance-remediation/SKILL.md) stage by stage.
- Baseline before any change; a red suite routes to `bugfix-remediation` first. Policy rules: `.shared/standards/maintenance-policy.md`. No council; escalate per the skill's stop conditions.
- Role charters live in `.agents/agents/`; the per-role Codex model matrix is in [pipeline-howto.md](../../../pipeline-howto.md).
