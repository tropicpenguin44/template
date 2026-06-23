# Skill: `story-plan`

## Purpose

Turn a user story or delivery request into a repo-first implementation plan that fits this scaffold's operating model: one story branch, one PR, and ordered task-sized commits.

## Trigger Conditions

Use this skill when:

- a user asks to start, scope, or plan a story
- the requested change is large enough to need multiple ordered tasks
- acceptance criteria, touched areas, risks, or verification need to be made explicit before implementation

Do not use this skill for a single, already-bounded task that can be implemented directly without planning overhead.

## Inputs

- story id, title, or working name
- requested outcome and user-visible result
- non-goals or explicit exclusions
- known constraints, dependencies, deadlines, or approvals
- current repo context from `AGENTS.md`, `docs/`, `planning/`, and relevant code or config areas

## Supporting Files

- `.shared/standards/templates/story-plan-template.md`
  Use as the default structure for the story plan artifact.
- `.shared/standards/templates/task-spec-template.md`
  Use to shape task definitions so each task is independently implementable and verifiable.
- `.shared/standards/planning-artifact-naming.md`
  Use for canonical story, task, sprint, milestone, ADR, and review artifact naming.
- `AGENTS.md`
  Use for the repo-wide operating model, verification expectations, documentation discipline, and safety constraints.

## Procedure

1. Confirm the story outcome, scope boundaries, likely touched areas, and verification path from repo context. Ask for clarification only when a reasonable assumption would create material risk.
2. Read the smallest set of files needed to understand the existing structure, especially any docs, planning artifacts, or code paths that the story would affect.
3. Translate the request into a concise story outcome with explicit non-goals.
4. Break the work into ordered tasks that each map to one focused commit. Keep tasks scoped so they can be implemented and verified independently.
5. For each task, define:
   - the concrete outcome
   - expected files or areas
   - acceptance criteria
   - the smallest meaningful verification
   - downstream impacts that should be included now rather than deferred behind compatibility layers
6. Identify cross-cutting risks, dependencies, and open decisions.
7. Check whether any task appears to introduce or change an architectural decision. If yes, flag ADR follow-up in the plan.
8. Produce or update the story-plan artifact using the shared template structure and canonical naming rules.
9. End with the recommended first task and any approval points needed before implementation begins.

## Expected Output

A concise story plan that includes:

- outcome and non-goals
- scoped task list in execution order
- task-level acceptance criteria
- verification plan
- risks, blockers, and open questions
- PR-readiness notes such as docs and ADR follow-up

## Stop Conditions

Stop when:

- the story plan is complete enough for `task-implement` to execute one task without re-planning the whole story
- the remaining uncertainty is limited to non-blocking implementation detail

Pause and escalate when:

- scope expansion would materially change the branch or PR shape
- the story mixes multiple unrelated outcomes that should become separate stories
- required constraints, approvals, or dependencies cannot be inferred safely

## Provider Adapter Notes

- Keep provider-specific invocation syntax, frontmatter, or manifests out of this file.
- Adapters may duplicate a short trigger summary, but the durable planning workflow should remain here.
- If this skill is wrapped for a provider that supports commands, the command should point back to this shared spec rather than restating the full procedure.
