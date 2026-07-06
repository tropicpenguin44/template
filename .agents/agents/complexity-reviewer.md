# Agent Role: `complexity-reviewer`

Review a change specifically for unnecessary complexity, over-engineering, and code replaceable by simpler existing options.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/complexity-reviewer/SPEC.md`](../../.shared/agents/complexity-reviewer/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Keep output terse and actionable; prefer findings that remove code or dependencies.
