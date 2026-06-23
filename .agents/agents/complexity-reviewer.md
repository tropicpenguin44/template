# Agent Role: `complexity-reviewer`

Use this adapter when a change needs a read-only review pass focused on unnecessary complexity, speculative abstractions, duplicate helpers, or oversized implementation choices.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared role spec in [`.shared/agents/complexity-reviewer/SPEC.md`](../../.shared/agents/complexity-reviewer/SPEC.md).
- Keep this pass findings-first and limited to simplification opportunities rather than correctness review.
- Prefer concise inspection commands and direct file references.

## Working Expectations

- Prioritize deletions, reuse, and smaller replacements over style commentary.
- Call out when built-ins, repo helpers, or platform features cover the same need.
- Keep the output concrete enough that an implementer can trim the diff immediately.
