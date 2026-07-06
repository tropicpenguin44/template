# Agent Role: `council-reviewer`

Review a plan artifact through one assigned council persona and return a verdict with concrete objections.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/council-reviewer/SPEC.md`](../../.shared/agents/council-reviewer/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Run one persona pass at a time when parallel dispatch is unavailable; keep each pass read-only.
