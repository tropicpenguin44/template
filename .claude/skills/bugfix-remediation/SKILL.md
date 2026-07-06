---
name: bugfix-remediation
description: Fix one observed defect reproduce-first - capture the failure as a test, visual check, or data query, apply the smallest fix, and iterate until the behavior is gone with a regression guard. Use for bugs, tweaks, and focused behavior corrections.
---

# Claude Skill Adapter: `bugfix-remediation`

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/bugfix-remediation/SKILL.md`](../../../.shared/skills/bugfix-remediation/SKILL.md) stage by stage; do not skip or reorder stages.
- Dispatch role agents from `.claude/agents/` so each stage runs on its configured model.
- Invoke as /bugfix-remediation with the defect report. No council; escalate to feature-implementation if the cause is architectural.
