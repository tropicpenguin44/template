# Claude Skill Adapter: `llm-council`

Use this adapter when a planning decision needs a five-lens pressure-test before implementation scope is finalized.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/llm-council/SKILL.md`](../../../.shared/skills/llm-council/SKILL.md).
- Keep Claude-specific framing thin and keep the durable workflow in the shared skill.
- Record only the durable planning summary unless the user explicitly wants the full transcript.
