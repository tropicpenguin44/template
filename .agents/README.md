# `.agents` Runtime Adapters

This directory holds provider-neutral or Codex-friendly adapters that make the durable assets in [`.shared/`](../.shared/) easier to discover and invoke during an agent session.

## Design Goals

- Keep long-lived workflow definitions in [`.shared/skills/`](../.shared/skills/) and [`.shared/agents/`](../.shared/agents/).
- Use thin Markdown adapters here so the runtime-facing format can evolve without changing shared canonical specs.
- Stay provider-neutral where possible while still being immediately useful in Codex-style sessions.

## Layout

- [`skills/`](./skills/): wrappers for reusable workflows a primary agent can apply directly.
- [`agents/`](./agents/): wrappers for role-oriented review or hygiene passes.

## Adapter Format

Each adapter should:

- state when to use it
- point to [AGENTS.md](../AGENTS.md) as the repo-wide contract
- reference the canonical shared spec by relative path
- add only runtime-facing notes that are useful for Codex or other non-Claude agents

The adapter should not duplicate the full workflow body from `.shared/`.

Current wrappers include planning, implementation, review, documentation, architecture, concise status-update flows, and optional decision-pressure-testing via `llm-council`.

The scaffold also supports paired execution and review behaviors. For example, `minimal-change` can drive a lean implementation pass while `complexity-reviewer` provides a dedicated simplification review separate from the normal correctness-oriented `code-reviewer`.