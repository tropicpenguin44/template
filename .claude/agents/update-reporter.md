# Claude Agent Adapter: `update-reporter`

Use this adapter when a concise collaborator update, status note, or planning-facing progress summary should follow the shared repo conventions.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared spec in [`.shared/agents/update-reporter/SPEC.md`](../../.shared/agents/update-reporter/SPEC.md).
- Keep Claude-specific framing thin and rely on the shared spec for durable behavior.

## Working Expectations

- Keep updates concise, factual, and decision-oriented.
- Prefer updating the relevant planning artifact over inventing a parallel summary format.
