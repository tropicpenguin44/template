---
name: bugfix-remediation
description: Fix one observed defect reproduce-first - capture the failure as a test, visual check, or data query, apply the smallest fix, and iterate until the behavior is gone with a regression guard. Use for bugs, tweaks, and focused behavior corrections.
---

# Skill: `bugfix-remediation` (Codex adapter)

Fix one observed defect through the reproduce-first loop.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/bugfix-remediation/SKILL.md`](../../../.shared/skills/bugfix-remediation/SKILL.md) stage by stage.
- Always reproduce before fixing; keep the regression check in the codebase. No council; escalate to `feature-implementation` if the root cause is architectural.
- Role charters live in `.agents/agents/`; the per-role Codex model matrix is in [pipeline-howto.md](../../../pipeline-howto.md).
