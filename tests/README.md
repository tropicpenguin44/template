# Tests

Use `tests/` for automated verification owned by the adopted project and by the scaffold itself.

## Conventions

- keep sanitized reusable fixtures under `tests/test_data/` when needed
- keep executable tests under `tests/test_scripts/` or a project-specific test package
- treat `tests/test_outputs/` as ephemeral output only

`pytest.ini` already redirects pytest cache and base-temp artifacts into ignored paths under `tests/test_outputs/`.
