# Connector Starters

These files are optional scaffold assets, not active project code.

Use them when an adopted project needs a starting point for common infrastructure primitives that should eventually live under that project's `src/` tree.

## Included Starters

- `azure_key_vault_reader.py`
  Minimal Azure Key Vault secret reader pattern.
- `odbc_connection.py`
  Minimal ODBC connection-string builder and connection helper pattern.

## Usage Rules

- Copy these into the adopted project's `src/` tree only when the project actually needs them.
- Tailor imports, configuration, logging, retries, and error handling to the adopted project's runtime standards.
- Do not treat these files as canonical shared runtime libraries. They are scaffold examples meant to accelerate project onboarding.
- If multiple real projects need the same hardened implementation, move that logic into a separately owned shared package instead of growing these examples indefinitely.

## Suggested Placement After Adoption

- Key Vault helper: `src/services/infra/` or `src/tools/`
- DB connectivity helper: `src/services/infra/` or `src/core/`

Keep orchestration logic out of these primitives. They should stay focused on configuration, authentication, connection management, and bounded helper behavior.