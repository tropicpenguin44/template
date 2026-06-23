# Test Path Rules

Scope: changes under `tests/`

Use these rules only when working in tests, fixtures, or test-support files.

## Rules

- Prefer the smallest test that proves the intended behavior or regression.
- Keep test fixtures sanitized. Do not introduce realistic secrets, tokens, or private data.
- Treat `tests/test_outputs/` as ephemeral output space, not as a home for durable fixtures or hand-maintained golden files unless the repo explicitly adopts them.
- Keep pytest cache and temporary artifacts under the configured ignored paths. Do not add new temp-output conventions at the repo root.
- Do not rewrite tests just to fit an implementation change if the previous behavior was the intended contract. Escalate the product or architecture question instead.
