---
name: release-readiness
description: Verify a milestone or release candidate is shippable - aggregate story acceptance evidence, run the full test/eval bench, audit docs, ADRs, and tracking, then produce a readiness report with draft release notes or a routed remediation list. Prepares releases; never publishes them.
---

# Skill: `release-readiness` (Codex adapter)

Verify a milestone or release candidate is shippable and prepare the release package.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/release-readiness/SKILL.md`](../../../.shared/skills/release-readiness/SKILL.md) stage by stage.
- It never tags, publishes, deploys, or merges to a protected branch — release execution stays with the user. Conventions: `.shared/standards/versioning-and-releases.md`.
- Role charters live in `.agents/agents/`; the per-role Codex model matrix is in [pipeline-howto.md](../../../pipeline-howto.md).
