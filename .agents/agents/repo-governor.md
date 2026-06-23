# Agent Role: `repo-governor`

Use this adapter when instructions, templates, wrappers, rules, or scripts may be drifting and the repo needs a governance-oriented audit.

## Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the top-level governance baseline.
- Follow the canonical shared role spec in [`.shared/agents/repo-governor/SPEC.md`](../../.shared/agents/repo-governor/SPEC.md).
- Separate duplication, drift, missing enforcement, and token-cost risks so findings stay actionable.
- Keep the audit read-only unless the user explicitly asks to implement the follow-up fixes.

## Working Expectations

- Identify the authoritative source before calling out drift.
- Prefer incremental remediation suggestions over broad governance rewrites.
- Summarize the most important repo-health findings first.
