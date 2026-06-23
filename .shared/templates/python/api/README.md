# API Starters

These files are optional scaffold assets, not active project code.

Use them when an adopted project needs a starting point for an external HTTP integration that should eventually live under that project's `src/` tree.

## Included Starters

- `http_client.py`
  Thin HTTP helper with timeout handling, auth/header hooks, and normalized error behavior.
- `service_client.py`
  Example API-specific client that shows how to keep endpoint behavior out of orchestration code.

## Usage Rules

- Copy these into the adopted project's `src/` tree only when the project actually needs them.
- Tailor configuration, auth behavior, retry policy, logging, and error mapping to the adopted project's runtime standards.
- Do not grow these into a universal API framework. They are scaffold examples meant to accelerate project onboarding.
- If multiple real projects need the same hardened implementation, move that logic into a separately owned shared package instead of expanding these examples indefinitely.

## Suggested Placement After Adoption

- Base HTTP helper: `src/services/infra/` or `src/tools/`
- API-specific client: `src/services/` or `src/tools/`

Keep business logic and orchestration logic out of these primitives. They should stay focused on transport, auth, endpoint access, and bounded response shaping.
