# Codex Provider Rules

Scope: changes under `.agents/` or work that is specific to Codex-facing adapters

Use these rules only for Codex-facing or provider-neutral adapters that exist to serve Codex workflows.

## Rules

- Keep `.agents/` adapters thin and defer repo-wide workflow, safety, and documentation rules to `AGENTS.md`.
- Prefer referencing shared skills, shared standards, and shared agent specs over copying their contents into Codex adapters.
- Do not add Codex-only behavior to shared root guidance unless the behavior is intentionally adopted for every provider.
- Keep adapters focused on routing, framing, and scope control. Reusable process detail belongs in `.shared/`.
- When Codex adapter guidance drifts from shared sources, reconcile the drift rather than preserving two competing versions.
