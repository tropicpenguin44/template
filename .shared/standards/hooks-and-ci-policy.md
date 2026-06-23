# Hooks And CI Policy

## Purpose

Define which quality and safety checks belong in local hooks, which belong in CI, and which gates are blocking versus advisory for this scaffold.

## Policy Boundary

This document defines enforcement points, not contributor etiquette. Behavioral guidance stays in `AGENTS.md`. Hard gates should be implemented through hooks, CI, branch protection, and approval workflows only after the underlying checks are stable and repeatable.

## Principles

- Prefer lightweight local feedback before remote enforcement.
- Block only on checks that are deterministic, documented, and owned by the repo.
- Keep advisory checks visible so the workflow can mature before stricter enforcement is added.
- Do not add brittle automation that depends on unstable file layouts, incomplete project code, or provider-specific runtime assumptions.
- Require explicit human approval for destructive, deploy, and release flows.

## Workflow Alignment

The expected delivery path for this repo is:

1. Implement one scoped story task on a story branch.
2. Run the smallest meaningful local verification for the touched area.
3. Open or update a PR that groups the story work for review.
4. Let CI validate the blocking shared checks plus any stable project-specific checks.
5. Merge through protected branch rules rather than direct pushes to `main`.

## Enforcement Tiers

### Blocking

These checks are intended to block merge or protected-branch updates once implemented in CI:

- branch protection on `main`, including no direct pushes
- required PR review before merge
- secret scanning on committed content and PRs
- repository health checks that validate scaffold integrity
- documentation drift checks for markdown links and authority references
- ADR presence or rationale when the change matches the ADR policy
- stable lint and test commands for code that the repo actually owns

### Advisory

These checks should surface feedback but should not block until the workflow proves they are stable:

- local hook reminders for task summaries, doc updates, and verification notes
- experimental or partial lint rules
- slow or flaky tests
- checks for future project codepaths that are still mostly stubbed
- provider-specific wrappers or editor integrations that may not exist for every contributor

## Local Hooks Policy

Local hooks should optimize for fast feedback, not surprise enforcement.

### Current Expectation

- Keep local hooks optional or non-blocking until the team validates the exact commands and runtimes.
- Use hooks to remind contributors to run shared checks and confirm story-task workflow expectations.
- Do not make local hooks the only place where a required check runs; blocking rules must also exist in CI or branch protection.

### Safe Starter Hooks

Low-risk hook responsibilities for this scaffold:

- `pre-commit`: remind or run fast read-only checks such as `py .shared/scripts/repo_health.py` and `py .shared/scripts/doc_sync_check.py`
- `pre-push`: remind contributors that protected branches, CI, and review gates apply to shared workflow changes

### Not Yet Appropriate For Hooks

- destructive cleanup automation
- deploy or release actions
- long-running test matrices
- checks that require networked services, provider-specific auth, or unstable local toolchains

## CI Policy

CI is the authoritative enforcement surface for merge readiness.

### Required CI Checks

The first blocking CI workflow for this scaffold should cover:

- repo health via `py .shared/scripts/repo_health.py`
- documentation sync via `py .shared/scripts/doc_sync_check.py`
- secret scanning
- any stable lint or test command that has been documented in the repo and applies to changed code

If a code-quality command is not yet stable, keep it advisory until the command, runtime, and ownership are clear.

### PR Readiness Checks

CI and PR templates should reinforce that each story PR includes:

- a scoped change tied to an ordered task
- verification notes
- documentation updated or intentionally skipped with rationale
- ADR created, updated, or explicitly not needed according to `.shared/standards/adr-policy.md`

### Failure Severity

- `ERROR`: merge-blocking. Use for broken required files, stale required docs, failed required tests, missing secret scanning coverage, or missing ADR follow-through when policy requires it.
- `WARN`: visible but non-blocking until promoted. Use for wrapper drift risk, missing optional adapters, or checks still being proven out.
- `SUGGEST`: improvement guidance only. Use for cleanup, future automation, or recommended but non-required repo enhancements.

## Branch Protection Policy

- `main` must be protected.
- Direct pushes to `main` are not allowed.
- Merges should require passing blocking CI checks.
- Merges should require at least one human review unless the team later documents a narrower exception.
- Force-push and branch deletion settings should remain conservative for protected branches.

## Secret Scanning Policy

- Secret scanning should run in CI or via the hosting platform on every PR and protected-branch update.
- Findings are blocking until triaged.
- Test fixtures must use sanitized placeholder values rather than realistic credentials.

## ADR And Documentation Gates

- Documentation checks are blocking when the changed behavior affects an authoritative document listed in `docs/document_authority.md`.
- ADR follow-through is blocking when the change matches the triggers in `.shared/standards/adr-policy.md`.
- If no documentation or ADR update is needed, the PR or task summary should state that explicitly.

## Destructive, Deploy, And Release Gates

The following must require explicit human approval and should never be auto-triggered from ordinary hooks:

- destructive data or environment actions
- production or shared-environment deployments
- release publication, tagging, or packaging steps
- permission or governance changes that alter repo controls

CI may prepare evidence for these actions, but the final approval step must stay explicit.

## Rollout Guidance

Implement enforcement in phases:

1. Document the policy and keep hooks lightweight.
2. Add stable read-only checks to CI as blocking.
3. Promote lint and tests from advisory to blocking only after they are deterministic and documented.
4. Add stronger approval workflows for deploy and release paths when those paths exist in the repo.

## Current Scaffold Status

- The shared repo health and documentation sync checks are intended to be the first blocking CI candidates.
- Local hook behavior should stay lightweight until the adopted project defines stable project-wide lint and test commands.
- Governance should stay stricter at merge time than at local-edit time.
