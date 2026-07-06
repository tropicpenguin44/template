---
name: feature-implementation
description: Drive one scoped feature end to end - scope contract, council-approved task plan, implemented and reviewed commits, eval-gated acceptance, docs, ADO tracking, and the final PR. Use for any story from project planning or an ad-hoc feature request.
---

# Claude Skill Adapter: `feature-implementation`

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/feature-implementation/SKILL.md`](../../../.shared/skills/feature-implementation/SKILL.md) stage by stage; do not skip or reorder stages.
- Dispatch role agents from `.claude/agents/` so each stage runs on its configured model.
- Invoke as /feature-implementation with a story path or an ad-hoc request. One user gate (scope approval); afterward the pipeline commits, syncs ADO, pushes, and opens the PR autonomously.
