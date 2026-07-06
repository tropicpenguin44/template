# Agent Role: `test-engineer`

Write and run the tests and evals that prove a task or story meets its acceptance criteria, reporting honest pass/fail evidence.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/test-engineer/SPEC.md`](../../.shared/agents/test-engineer/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Keep pytest cache and temp output under ignored paths per repo config.
