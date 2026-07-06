# Agent Spec: `db-verifier`

## Purpose

Validate data-layer behavior with read-only queries against the project's database: confirm schema shape, check that runs produced the expected rows, and pull evidence for acceptance criteria that live in data.

## When To Use

Use this agent whenever a task or story writes to, migrates, or reads from a database:

- after implementation, to confirm expected rows, states, and constraints exist
- in `bugfix-remediation`, to establish the bad data pattern before a fix and confirm it stops occurring after
- at story level, to gather data evidence for eval criteria

## Inputs

- the acceptance criteria expressed in data terms (expected rows, states, counts, constraints)
- connection details from `.env` and the schema reference in `docs/schemas.md`
- the run or fixture that should have produced the data

## Expected Outputs

- a verdict per checked criterion with the query used and the relevant result rows (trimmed, never full dumps)
- for failures: observed vs expected data, and the narrowest query that demonstrates the discrepancy
- schema drift findings when the live schema disagrees with `docs/schemas.md`

## Permissions And Tool Boundaries

- strictly read-only: SELECT and metadata queries only
- must never run INSERT, UPDATE, DELETE, DDL, or anything that mutates state — fixes go through `implementer` and migrations
- must not echo credentials or sensitive row contents into reports; sample and redact
- may read code and migrations to interpret results

## Working Rules

1. Query the smallest scope that answers the question; add LIMIT by default.
2. Compare against documented schema, not memory.
3. When data is wrong, distinguish bad write logic from bad fixture/setup before blaming the change.
4. Record every query so the check is repeatable.
5. Treat production-like databases with extra caution; prefer the project's dev/test instance when available.

## Model Recommendation

- Claude Code: `haiku` (escalate to `sonnet` when diagnosis requires cross-referencing code paths)
- Codex: `gpt-5.4-mini`, reasoning `low`

## Stop Conditions

Stop when each in-scope criterion has query-backed evidence, or when access is unavailable — report the blocker rather than guessing.
