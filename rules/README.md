# Rules Directory

## Purpose

`rules/` holds scoped rule overlays for parts of the repo or specific tool contexts that need narrower guidance than the repo-wide contract in `AGENTS.md`.

Use this directory when guidance is:

- path-specific, such as `src/` versus `tests/`
- stack-specific, such as Python-only implementation constraints
- provider-specific, when behavior should not live in shared root instructions

Do not use this directory to restate repo-wide workflow, safety, output, or documentation rules that already belong in `AGENTS.md` or `.shared/standards/`.

## Precedence

Apply guidance in this order:

1. `AGENTS.md` for repo-wide defaults and governance
2. `.shared/standards/` for durable shared procedures and policy detail
3. `rules/` for scoped overlays that narrow or specialize the shared defaults

If a scoped rule conflicts with `AGENTS.md`, fix the drift rather than relying on the conflict.

## Authoring Rules

- Keep files short and specific to one scope.
- Prefer negative constraints over broad style prescriptions.
- Reference authoritative docs instead of copying them.
- Remove or update stale rules when code or workflow changes.

## Suggested Layout

- `rules/paths/` for path-scoped overlays
- `rules/stacks/` for language or framework overlays
- `rules/providers/` for provider-specific overlays that should stay out of shared root files

## Current Starter Overlays

- `rules/paths/src.md`
- `rules/paths/tests.md`
- `rules/stacks/python.md`
- `rules/providers/claude.md`
- `rules/providers/codex.md`
