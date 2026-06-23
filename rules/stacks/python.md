# Python Stack Rules

Scope: Python code, scripts, and tests in this repo

Use these rules when editing Python implementation, automation, or Python-backed tests.

## Rules

- Follow the existing repo command surface before adding a new Python entrypoint or helper script.
- Prefer standard-library solutions unless an external dependency clearly earns its cost and the repo intends to own it.
- Keep scripts repeatable and repo-root relative where practical so they work in shared automation and CI.
- Fail clearly on missing inputs or invalid state. Do not hide setup or runtime problems behind silent fallback behavior.
- When adding or changing pytest-based verification, keep it aligned with `pytest.ini` so cache and base-temp files stay under `tests/test_outputs/`.
