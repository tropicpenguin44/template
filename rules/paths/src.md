# Source Path Rules

Scope: changes under `src/`

Use these rules only when working in implementation code under `src/`.

## Rules

- Prefer extending an existing module or workflow before creating a new entrypoint, script, or parallel structure.
- Do not add compatibility shims, fallback code paths, or duplicate legacy behavior unless the task explicitly requires them.
- Keep the changed surface area small and reversible. Avoid broad reorganizations during a scoped task.
- If a source change alters architecture, boundaries, or long-lived ownership, update the relevant docs and trigger ADR review when policy requires it.
- Add or update targeted tests in the same task when behavior changes. If tests are intentionally skipped, state why.
- Treat `src/` as project-specific implementation space. Reusable starter examples should live under `.shared/` until an adopted project intentionally copies them in.