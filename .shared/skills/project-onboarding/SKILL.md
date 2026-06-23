# Skill: `project-onboarding`

## Purpose

Adopt this repository template for a new real project without carrying forward scaffold residue, duplicated workflow definitions, or project-specific guesswork.

## Trigger Conditions

Use this skill when:

- a team is picking up the template for a brand-new project
- the scaffold needs to be converted into a project-specific working repository
- onboarding should leave behind filled-in project docs, chosen workflows, and a clean `src/` starting shape

Do not use this skill when the repository is already adopted and the task is just to brief a new contributor on the existing project.

## Inputs

- project name and concise problem statement
- intended users or stakeholders
- preferred stack and runtime shape
- whether Azure DevOps mirroring is in scope
- any initial milestones, constraints, or ownership expectations

## Supporting Files

- `ONBOARDING.md`
  Use as the human-readable adoption checklist.
- `docs/project_brief.md`
  Use for concise project framing.
- `docs/project_context.md`
  Use for domain and stakeholder context.
- `docs/current_architecture.md`
  Use for the adopted project's runtime architecture.
- `docs/runtime_runbook.md`
  Use for operational guidance once the project has runnable surfaces.
- `planning/project_onboarding.md`
  Use for project-specific automation preferences.
- `planning/ado_config.md`
  Use only if ADO mirroring is part of the project.
- `src/README.md`
  Use for the recommended orchestration-first implementation shape.
- `AGENTS.md`
  Use for repo-wide workflow, verification, and documentation expectations.

## Procedure

1. Read `AGENTS.md`, `ONBOARDING.md`, and `docs/document_authority.md` before changing project-facing docs.
2. Confirm the adopted project's scope, stack, owners, and whether ADO mirroring is actually needed.
3. Replace template placeholders in `docs/project_brief.md`, `docs/project_context.md`, `docs/current_architecture.md`, `docs/runtime_runbook.md`, and `planning/project_onboarding.md`.
4. If the project will use Azure DevOps mirroring, fill in `planning/ado_config.md` and validate it. Otherwise leave it clearly optional or remove it as a project-specific tailoring step.
5. Establish the initial implementation shape under `src/` while keeping `orchestration/` as the composition layer for workflow-heavy systems.
6. Remove any sample, probe, or generated artifacts that make the repo look like a previously exercised project.
7. Run the lightweight scaffold checks and record any deliberate skips.
8. End with a summary of what was adopted, what remains to be filled in, and which workflows are active.

## Expected Output

A clean adopted-project starting point with project-facing docs filled in, template residue removed, onboarding preferences configured, a clear `src/` direction, and optional ADO mirroring configured only if the project intends to use it.

## Stop Conditions

Stop when the repo reads like a fresh project starting point rather than a generic scaffold demo, and a teammate can tell where new project work belongs without asking.
