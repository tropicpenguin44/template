# Skill: `review-ready`

## Purpose

Assess whether a story or branch is ready for review by checking verification status, documentation and ADR hygiene, and the quality of the reviewer-facing summary.

## Trigger Conditions

Use this skill when:

- a user asks whether work is ready for PR or review
- implementation for one or more planned tasks is complete and needs reviewer packaging
- a concise PR summary, checklist, or gap analysis is needed before handoff

Do not use this skill as a substitute for implementing missing code, tests, docs, or ADR work.

## Inputs

- story id, branch context, or PR context
- completed task summaries or story plan
- changed files and affected areas
- verification already run and any checks still pending
- relevant docs, ADRs, and planning artifacts

## Supporting Files

- `.shared/standards/templates/pr-template.md`
  Use as the default PR-ready summary structure.
- `.shared/standards/templates/review-report-template.md`
  Use when readiness review uncovers blocking findings or verification gaps.
- `.shared/standards/templates/doc-hygiene-report-template.md`
  Use when documentation drift or missing updates need to be called out explicitly.
- `.shared/standards/templates/adr-template.md`
  Use if review readiness depends on a missing architectural record.
- `.shared/standards/planning-artifact-naming.md`
  Use for canonical ADR, review group, review task, story, and task naming.
- `AGENTS.md`
  Use for verification expectations, documentation discipline, and the required final summary shape.

## Procedure

1. Gather the implemented task context, changed areas, and intended story outcome.
2. Check whether each planned task appears complete enough for review and whether any obvious scope drift occurred.
3. Verify that meaningful checks were run for the changed files and broadened appropriately where shared behavior changed.
4. Identify what was not verified and whether the remaining gaps are blocking, risky, or acceptable to surface to reviewers.
5. Review documentation hygiene:
   - README, runbook, architecture, planning, or other docs changed when expectations or behavior changed
   - ADR links exist when an architectural decision was introduced or altered
6. Draft the reviewer-facing summary using the PR template structure:
   - story outcome
   - task commits or task summaries
   - verification performed
   - docs and ADR links
   - remaining risks and follow-up items
7. If blocking gaps remain, report them findings-first instead of claiming readiness.
8. End with a clear readiness decision: ready, ready with noted risks, or not ready.

## Expected Output

A review-readiness package that includes:

- readiness decision
- PR-ready summary or body draft
- verification status and gaps
- docs and ADR status
- blocking findings or residual risks for reviewers

## Stop Conditions

Stop when:

- the story or branch has a clear readiness decision and supporting summary
- reviewers would understand what changed, what was verified, and what still needs attention

Pause and escalate when:

- missing tests, docs, or ADR work are substantial enough that review would be premature
- required context such as the task plan or changed-file scope is unavailable
- the branch includes unrelated changes that need to be separated before review

## Provider Adapter Notes

- Adapters may expose this as a `/review-ready` command or reviewer-prep workflow.
- Findings-first reporting should stay consistent across providers even if the output format differs.
- Provider wrappers may add tool routing or lightweight checklists, but the durable readiness criteria belong here.
