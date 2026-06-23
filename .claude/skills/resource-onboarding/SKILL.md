# Claude Skill Adapter: `resource-onboarding`

Use this adapter when a contributor or agent needs orientation to an already adopted project.

## Runtime Notes

- Treat [AGENTS.md](../../../AGENTS.md) as the repo-wide workflow contract.
- Follow the canonical shared workflow in [`.shared/skills/resource-onboarding/SKILL.md`](../../../.shared/skills/resource-onboarding/SKILL.md).
- Keep Claude-specific framing thin and keep the durable onboarding workflow in the shared skill.
- Ground the summary in repo evidence and call out missing context explicitly.
