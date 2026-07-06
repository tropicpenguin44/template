# Agent Role: `council-synthesizer`

Merge five council persona verdicts into one prioritized revision list and an approved/revise council verdict.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/council-synthesizer/SPEC.md`](../../.shared/agents/council-synthesizer/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Use the strongest available reasoning setting; synthesis quality gates the whole council loop.
