# Skill: `resource-onboarding`

## Purpose

Onboard a contributor, reviewer, or agent onto an already adopted project by reconstructing the current project context, architecture, workflow state, and immediate next actions from the repo.

## Trigger Conditions

Use this skill when:

- a new person is joining an existing project
- an agent needs a fast but durable orientation to the current repo state
- a teammate asks for a project brief plus current execution context

Do not use this skill to adopt the template for a new project. Use `project-onboarding` for that.

## Inputs

- target audience and their role
- whether the need is broad project orientation or narrow task onboarding
- any active goal, story, or review artifact to prioritize

## Supporting Files

- `ONBOARDING.md`
  Use for the recommended reading order.
- `docs/project_brief.md`
  Use for concise project framing.
- `docs/project_context.md`
  Use for domain vocabulary and stakeholders.
- `docs/current_architecture.md`
  Use for runtime boundaries and major flows.
- `docs/runtime_runbook.md`
  Use for runtime and operational expectations.
- `planning/project_onboarding.md`
  Use for owners, contributors, and workflow preferences.
- `planning/goals/`
  Use for active bounded implementation goals.
- `planning/milestones/` and `planning/reviews/`
  Use when durable project-delivery context exists there.
- `AGENTS.md`
  Use for workflow, verification, and summary expectations.

## Procedure

1. Read `AGENTS.md`, `docs/project_brief.md`, and `docs/project_context.md` first.
2. Read `docs/current_architecture.md` and `docs/runtime_runbook.md` to understand the implemented system and operational constraints.
3. Read `planning/project_onboarding.md` for owners, contributors, and workflow preferences.
4. Inspect the active goal, story, or review artifacts that most directly affect the audience's next work.
5. Summarize what the project does, which modules or flows matter most right now, the active owners, constraints, and review gates, and the next recommended reading or coding surface.
6. Call out missing project docs plainly instead of inventing project context.

## Expected Output

A concise onboarding summary that helps the contributor understand the project's purpose, the current architecture and operating model, the active planning state, and the next concrete place to start.

## Stop Conditions

Stop when the intended audience could productively start reading, reviewing, or implementing without first rediscovering repo context from scratch.
