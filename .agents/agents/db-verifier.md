# Agent Role: `db-verifier`

Validate data-layer behavior with strictly read-only queries: schema shape, expected rows, and data evidence for acceptance criteria.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/db-verifier/SPEC.md`](../../.shared/agents/db-verifier/SPEC.md).
- Recommended Codex model for this role is listed in the spec's Model Recommendation section and in [pipeline-howto.md](../../pipeline-howto.md).
- Use the project's CLI client (psql, sqlcmd, etc.) with credentials from .env; never echo credentials.
