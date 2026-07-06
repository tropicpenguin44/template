---
name: project-implementation
description: Turn a project brief into a scoped project repo - council-approved charter and stack, milestones and stories ready for feature-implementation, architecture docs, eval bench, external systems, ADO items, and a scaffold PR. Use when starting a new project from a brief.
---

# Skill: `project-implementation` (Codex adapter)

Turn a project brief into a fully scoped, council-approved project repo scaffolded from this template.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/project-implementation/SKILL.md`](../../../.shared/skills/project-implementation/SKILL.md) stage by stage; do not skip or reorder stages.
- Two user gates: charter approval and external-systems input. Scaffold by copying this template without `.git`.
- Role charters live in `.agents/agents/`; the per-role Codex model matrix is in [pipeline-howto.md](../../../pipeline-howto.md).
