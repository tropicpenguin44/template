---
name: project-implementation
description: Turn a project brief into a scoped project repo - council-approved charter and stack, milestones and stories ready for feature-implementation, architecture docs, eval bench, external systems, ADO items, and a scaffold PR. Use when starting a new project from a brief.
---

# Claude Skill Adapter: `project-implementation`

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide contract.
- Execute the canonical pipeline in [`.shared/skills/project-implementation/SKILL.md`](../../../.shared/skills/project-implementation/SKILL.md) stage by stage; do not skip or reorder stages.
- Dispatch role agents from `.claude/agents/` so each stage runs on its configured model.
- Invoke as /project-implementation with a brief path or prose. Two user gates: charter approval and external-systems input.
