# Agent Role: `code-reviewer`

Review a change for correctness, regressions, maintainability risk, and missing verification with findings-first reporting.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/code-reviewer/SPEC.md`](../../.shared/agents/code-reviewer/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Prefer concise inspection commands and direct file references.
