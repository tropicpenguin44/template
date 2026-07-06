---
name: feature-implementation
description: Drive one scoped feature end to end - scope contract, council-approved task plan, implemented and reviewed commits, eval-gated acceptance, docs, ADO tracking, and the final PR. Use for any story from project planning or an ad-hoc feature request.
---

# Skill: `feature-implementation` (Codex adapter)

Drive one scoped feature from initial prompt to merged-ready PR through the fixed stage sequence.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/feature-implementation/SKILL.md`](../../../.shared/skills/feature-implementation/SKILL.md) stage by stage; do not skip or reorder stages.
- One user gate: Stage 1 scope approval. Afterward the pipeline commits, syncs ADO, pushes, and opens the PR autonomously.
- Run the stages as sequential role passes when subagent dispatch is unavailable; role charters live in `.agents/agents/`, and the per-role Codex model matrix is in [pipeline-howto.md](../../../pipeline-howto.md).
