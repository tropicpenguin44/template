# Claude Provider Rules

Scope: changes under `.claude/` or work that is specific to Claude-facing adapters

Use these rules only for Claude-specific wrappers, commands, hooks, or skills.

## Rules

- Keep Claude-facing files thin. Point back to `AGENTS.md`, `.shared/standards/`, and `.shared/skills/` instead of re-describing shared policy.
- Put Claude-only affordances under `.claude/`. Do not leak provider-specific behavior into shared root docs unless the behavior affects every provider.
- Prefer adapter language over duplicated procedure text. If a wrapper becomes long, move the reusable procedure into `.shared/` and keep only the pointer here.
- Treat hook behavior as advisory until the underlying command is stable, documented, and suitable for CI-backed enforcement.
- When a Claude-specific wrapper and a shared source disagree, update the wrapper to match the shared authority or fix the shared source in the same change.
