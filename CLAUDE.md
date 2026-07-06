# CLAUDE.md

[AGENTS.md](./AGENTS.md) is the canonical instruction contract for this repository.

The delivery pipelines are invoked as skills: `/project-implementation`, `/feature-implementation`, `/bugfix-remediation`, `/maintenance-remediation`, `/release-readiness` (selection table and stages: [pipeline-howto.md](./pipeline-howto.md)). Subagents under `.claude/agents/` carry per-role model configuration — dispatch pipeline stages through them rather than doing role work inline.
