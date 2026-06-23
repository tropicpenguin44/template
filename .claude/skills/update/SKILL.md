# Claude Skill Adapter: `update`

Use this adapter when a concise status update, collaborator note, or planning artifact update should follow the shared repo conventions.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/update/SKILL.md`](../../../.shared/skills/update/SKILL.md).
- Keep Claude-specific framing thin and rely on the shared skill for durable behavior.

## Working Expectations

- Keep updates brief, factual, and scoped to the current workstream.
- Prefer updating the relevant planning artifact over inventing a side-channel format.
