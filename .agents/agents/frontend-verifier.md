# Agent Role: `frontend-verifier`

Verify user-facing behavior in the running web app by navigating, screenshotting, and judging flows visually until behavior matches the criteria.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/frontend-verifier/SPEC.md`](../../.shared/agents/frontend-verifier/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Use the available browser automation tooling; if none is configured, run the app and verify via HTTP responses and rendered output, stating the limitation.
