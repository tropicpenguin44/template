# Source Layout

This scaffold includes a lightweight implementation skeleton under `src/`.

## Included Directories

- `orchestration/`
  Main composition layer for multi-step workflows and use cases.
- `services/`
  Reusable business services and integration adapters.
- `contracts/`
  Stable request, response, event, and persistence contracts.
- `core/`
  Shared domain rules, configuration, and cross-cutting code.
- `api/`
  External entrypoints such as HTTP routes, CLI adapters, and event consumers.
- `models/`
  Internal data models when a separate modeling layer is useful.
- `tools/`
  Bounded helper integrations and tool wrappers.

## Working Guidance

- Keep `orchestration/` as the primary composition surface.
- Put reusable logic in `services/` or `core/` instead of embedding it directly in interfaces.
- Keep external interfaces thin and route real execution into orchestration.
- Collapse or remove directories the adopted project does not need rather than preserving empty parallel layers forever.
- If the adopted project prefers a package wrapper such as `src/<project_package>/...`, keep the same boundaries inside that package.
- Keep `src/` project-specific. Shared starter patterns belong under `.shared/` until a real project chooses to adopt them.