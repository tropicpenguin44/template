# Skill: `doc-sync`

## Purpose

Check documentation drift after a change, update the relevant docs, and explicitly record when no documentation update is needed.

## Trigger Conditions

Use this skill when:

- implementation changed behavior, workflow, setup, architecture, or contributor expectations
- a task is wrapping up and documentation status needs to be made explicit
- PR readiness or review uncovered possible documentation drift

Do not use this skill as a substitute for writing the missing code or tests behind the documented change.

## Inputs

- story, task, branch, or PR context
- changed files or affected areas
- verification already run
- related ADRs or architectural notes when relevant

## Supporting Files

- `.shared/standards/documentation-hygiene.md`
  Use as the source of truth for which documentation surfaces must be checked.
- `.shared/standards/templates/doc-hygiene-report-template.md`
  Use when the change needs an explicit documentation hygiene artifact.
- `.shared/standards/adr-policy.md`
  Use to determine whether doc sync must include ADR creation or updates.
- `docs/document_authority.md`
  Use when determining which file should own a given piece of durable guidance.

## Procedure

1. Restate the change scope and touched areas.
2. Check the likely documentation surfaces from the documentation hygiene standard.
3. For each relevant surface, decide whether to:
   - update it now
   - leave it unchanged with a reason
   - defer it with an explicit risk note
4. Run the ADR decision check when the change appears architectural.
5. Make the smallest set of doc updates that keeps the repo authoritative and aligned.
6. Record the documentation outcome:
   - docs updated
   - docs intentionally skipped
   - follow-up docs work
7. Ensure reviewers can see the documentation status in the task summary, PR summary, or a dedicated doc hygiene report.

## Expected Output

A documentation sync result that includes:

- the docs checked
- docs updated or intentionally skipped
- rationale for any no-doc-change decision
- follow-up risk or work if documentation is deferred

## Stop Conditions

Stop when:

- the relevant docs are aligned with the change, or
- a clear written rationale exists for why no update was required

Pause and escalate when:

- multiple docs disagree and the authoritative source is unclear
- the change should alter repo-wide guidance rather than local docs only
- documentation debt would create a risky mismatch for reviewers or future contributors

## Provider Adapter Notes

- Adapters may expose this as `/docs-sync` or include it inside task-finish or review-ready flows.
- Wrapper-specific checklists should stay short and point back to the shared standard.
