# `.agents` Runtime Adapters

This directory holds provider-neutral or Codex-friendly adapters that make the durable assets in [`.shared/`](../.shared/) easier to discover and invoke during an agent session.

## Design Goals

- Keep long-lived workflow definitions in [`.shared/skills/`](../.shared/skills/) and [`.shared/agents/`](../.shared/agents/).
- Use thin Markdown adapters here so the runtime-facing format can evolve without changing shared canonical specs.
- Stay provider-neutral where possible while still being immediately useful in Codex-style sessions.

## Layout

- [`skills/`](./skills/): Codex skills (`<name>/SKILL.md` per the open Agent Skills standard). Codex discovers these from the repo root automatically, so the pipelines are invocable from the Codex skills selector (`/skills` or `$name`) and by implicit matching.
- [`agents/`](./agents/): role charters the pipelines dispatch (implementation, testing, reviews, verification, docs, delivery).

## Adapter Format

Each adapter should:

- state when to use it
- point to [AGENTS.md](../AGENTS.md) as the repo-wide contract
- reference the canonical shared spec by relative path
- add only runtime-facing notes that are useful for Codex or other non-Claude agents

The adapter should not duplicate the full workflow body from `.shared/`.

Current wrappers cover the five delivery pipelines (`project-implementation`, `feature-implementation`, `bugfix-remediation`, `maintenance-remediation`, `release-readiness`), the `adr` skill, and the role agents those pipelines dispatch (implementation, testing, reviews, verification, docs, and delivery). See [pipeline-howto.md](../pipeline-howto.md) for how the pipelines run and which model each role should use.