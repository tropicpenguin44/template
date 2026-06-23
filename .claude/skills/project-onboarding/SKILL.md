# Claude Skill Adapter: `project-onboarding`

Use this adapter when the template is being adopted for a new real project.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/project-onboarding/SKILL.md`](../../../.shared/skills/project-onboarding/SKILL.md).
- Keep Claude-specific framing thin and push durable onboarding behavior into the shared skill.
- Leave behind project-facing docs and decisions, not just conversational guidance.
