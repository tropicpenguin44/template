# Skill: `task-implement`

## Purpose

Implement one scoped task from a story plan from intake through verification while preserving the repo rule that each task should be a focused, reviewable unit of change.

## Trigger Conditions

Use this skill when:

- a task from a story plan is selected for execution
- the requested work has a defined scope, acceptance criteria, and likely verification path
- the user asks to "build out", "implement", "finish", or "take" a single task

Do not use this skill to execute multiple planned tasks at once unless the user explicitly changes the story plan first.

## Inputs

- task id and short title
- task goal, scope, and acceptance criteria
- relevant story-plan context and ordering constraints
- expected files, code paths, docs, or configs likely to change
- verification expectations and any known risks or approvals

## Supporting Files

- `.shared/standards/templates/task-spec-template.md`
  Use as the default structure when the task needs to be restated or formalized before edits begin.
- `.shared/standards/templates/adr-template.md`
  Use when the task introduces a meaningful architectural decision or changes an existing one.
- `AGENTS.md`
  Use for implementation guardrails, verification expectations, documentation updates, and final output discipline.

## Procedure

1. Confirm that exactly one scoped task is being implemented. If the request blends multiple tasks, split them or ask the user to choose before editing.
2. Restate the task outcome, scope boundaries, touched areas, acceptance criteria, and verification plan from the available task or story context.
3. Inspect the relevant files before editing so the task extends current repo patterns rather than creating parallel structures.
4. Identify any required follow-on changes that belong inside the same task scope, such as tests, docs, config updates, or small call-site adjustments.
5. Implement the smallest reversible change that satisfies the task. Prefer extending existing code paths, modules, templates, or workflows.
6. Keep the task bounded:
   - no unrelated refactors
   - no opportunistic PR-wide cleanup
   - no fallback or compatibility layers added only to avoid finishing the scoped change cleanly
7. Run the smallest meaningful verification first, then broaden checks only if the task affects shared or cross-cutting behavior.
8. Update docs when behavior, setup, workflow, architecture, or expectations changed. If documentation is intentionally skipped, make that explicit.
9. Check whether the task should create or update an ADR. If yes, flag or complete that follow-up before calling the task done.
10. End with a completion summary that includes changed files, verification performed, docs updated or intentionally skipped, unresolved risks, and the next recommended task.

## Expected Output

A completed task state that includes:

- the implemented change
- targeted verification results
- required docs or ADR follow-up handled or explicitly called out
- a concise task summary suitable for commit or PR preparation

## Stop Conditions

Stop when:

- the selected task's acceptance criteria are satisfied
- verification appropriate to the task scope has been run or clearly documented as not run
- the task summary is ready for commit-level review

Pause and escalate when:

- new work would cross into another planned task
- fulfilling the task safely requires a material scope change
- conflicting local changes or missing context make it unsafe to continue on assumption

## Provider Adapter Notes

- Provider adapters may expose this skill as a `/task-start` or task-execution command, but should not move the durable workflow out of this file.
- Tool permissions, command metadata, and provider-specific checklists belong in adapters, not here.
- Providers that support subagents should keep this skill scoped to one task at a time and avoid PR-wide review behavior during implementation.
