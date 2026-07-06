---
name: release-readiness
description: Verify a milestone or release candidate is shippable - aggregate story acceptance evidence, run the full test/eval bench, audit docs, ADRs, and tracking, then produce a readiness report with draft release notes or a routed remediation list. Prepares releases; never publishes them.
---

# Claude Skill Adapter: `release-readiness`

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/release-readiness/SKILL.md`](../../../.shared/skills/release-readiness/SKILL.md) stage by stage; do not skip or reorder stages.
- Dispatch role agents from `.claude/agents/` so each stage runs on its configured model.
- Invoke as /release-readiness with the milestone (`M*`), story set, or version intent. It never tags, publishes, deploys, or merges to a protected branch — release execution stays with the user. Conventions: `.shared/standards/versioning-and-releases.md`.
