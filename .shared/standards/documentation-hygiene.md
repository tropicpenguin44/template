# Documentation Hygiene Standard

## Purpose

Define the documentation surfaces that should be checked after code, config, workflow, or architecture changes so repo guidance does not drift away from implementation.

## Core Principle

Every scoped change should either:

- update the affected docs in the same task or story, or
- explicitly record why no documentation update was needed

## Documentation Surfaces To Check

Review these surfaces after meaningful changes:

- `README.md` for repo purpose, setup expectations, scaffold status, and top-level structure
- `AGENTS.md` for durable repo-wide workflow and behavior rules
- `docs/project_brief.md` and `docs/project_context.md` only when durable adopted-project context or onboarding guidance changed
- `docs/current_architecture.md` for implemented architecture, boundaries, and integrations
- `docs/runtime_runbook.md` for run, debug, support, and operational steps
- `docs/document_authority.md` for which files are authoritative for key topics
- `planning/` artifacts when task status, workflow, review state, or delivery tracking changes
- temporary local scaffold-build notes only when they are intentionally kept and still relevant to the current change
- ADRs under `docs/adr/` when an architectural decision is introduced or changed

## High-Signal Update Triggers

Check for doc updates when a change affects:

- setup, install, run, or debugging steps
- architecture, component boundaries, or integration flows
- user or contributor workflow expectations
- planning process, repo governance, or review readiness
- data contracts, persistence behavior, or migration expectations
- security, approval, or operational support procedures

## Decision Rules By Surface

- Update `README.md` when the repo's current state, entrypoints, or top-level navigation changed.
- Update `AGENTS.md` only for durable repo-wide rules. Move reusable procedures into `.shared/` instead of expanding root instructions.
- Keep scaffolding-exercise progress notes, temporary rollout notes, and implementation tracking out of `docs/` unless they change durable architecture or runtime guidance.
- Update architecture docs when a change alters implemented structure, boundaries, responsibilities, or external integrations.
- Update the runbook when a teammate would need different commands, environment setup, debugging steps, or support actions after the change.
- Update planning artifacts when story state, task ordering, review notes, collaborator status, or adoption status changed.
- Create or update an ADR when the ADR policy says the change is architectural.

## Documentation Hygiene Workflow

1. Restate the change scope and the code or config areas touched.
2. Check the likely documentation surfaces, starting with the smallest relevant set.
3. Decide for each surface whether it:
   - must be updated now
   - should be linked to an existing authoritative source
   - can be intentionally skipped with a written reason
4. Record the result in a doc hygiene note, task summary, PR summary, or review artifact.
5. If documentation debt is intentionally deferred, describe the risk and the follow-up owner or task when possible.

## Recommended Artifact

Use `.shared/standards/templates/doc-hygiene-report-template.md` when:

- multiple docs might be drifting
- a reviewer needs explicit documentation status
- no-doc-change needs to be justified for a meaningful change

## Review Expectation

A task or PR is not documentation-complete until the relevant docs were updated or a clear no-update rationale was recorded.
