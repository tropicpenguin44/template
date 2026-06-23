# Skill: `update`

## Purpose

Produce a short, decision-oriented status update for a task, user story, sprint, collaborator workstream, standup, or overall project health using the canonical templates in `planning/standards/`.

## Trigger Conditions

Use this skill when:

- a user asks for a current-state summary, progress update, standup note, sprint status, collaborator status, or project health snapshot
- a planning or review artifact needs to be condensed into a crisp status report
- the repo needs a shared reporting format that stays grounded in `planning/standards/`

Do not use this skill to create a full implementation plan, to review code quality in depth, or to replace the underlying planning artifacts that the update summarizes.

## Inputs

- target scope: task, story, sprint, collaborator, standup, or project health
- current source artifacts such as `planning/`, review notes, docs, or change summaries
- known blockers, risks, ownership, and next actions
- audience and cadence if provided

## Supporting Files

- `planning/standards/task_update.md`
  Use for task-level progress summaries.
- `planning/standards/story_update.md`
  Use for story-level progress summaries.
- `planning/standards/sprint_review.md`
  Use for sprint-level summaries.
- `planning/standards/collaborator_update.md`
  Use for collaborator or owner-specific status summaries.
- `planning/standards/standup_review.md`
  Use for day-level standup summaries.
- `planning/standards/project_health.md`
  Use for overall project or repo health summaries.
- `AGENTS.md`
  Use for output discipline, scope control, and verification expectations.
- `docs/document_authority.md`
  Use to keep delivery reporting in `planning/` rather than turning `docs/` into a project-status surface.

## Procedure

1. Confirm the reporting scope and audience from the request. If not stated, infer the narrowest useful scope.
2. Read only the source artifacts needed to reconstruct current state. Prefer `planning/` for delivery status; use `docs/` only when architecture or runtime context affects the update.
3. Choose the matching template from `planning/standards/`.
4. Summarize the current state in short, high-signal terms:
   - current status
   - completed or in-flight work
   - blockers or risks
   - confidence or health signal when relevant
   - next action and owner when the template calls for it
5. Call out missing evidence instead of inventing status. If verification or ownership is unclear, say so plainly.
6. Keep the update concise. Prefer a short summary that helps a teammate decide what to do next.
7. When the update is about the scaffold itself, route any durable status artifact to `planning/` or another explicit project-management surface instead of `docs/`.

## Expected Output

A short status artifact or response that:

- follows the closest matching template in `planning/standards/`
- reflects only evidence available in the repo or user-provided context
- identifies blockers, risks, and next action clearly
- stays concise enough for handoff, standup, or health reporting

## Stop Conditions

Stop when:

- the requested scope has a clear status, blockers, and next action
- a teammate could read the update and understand what needs attention next

Pause and escalate when:

- the request spans multiple unrelated scopes that should be reported separately
- the available planning artifacts are too stale or incomplete to support a trustworthy update
- the user is asking for project-health claims that the repo evidence cannot support

## Provider Adapter Notes

- Adapters may expose this as an `/update` command or status helper.
- Keep the durable reporting logic here and the reporting templates in `planning/standards/`.
- Provider wrappers should stay thin and avoid duplicating the full reporting procedure.
