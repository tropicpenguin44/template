# Planning Artifact Naming

## Purpose

Define the canonical naming scheme for planning, ADR, and review artifacts so IDs stay sortable, human-readable, and consistent across providers, templates, and automation.

## Canonical Filenames And Folders

Planning artifacts nest: every level (milestone, sprint, user story, task) is a folder named `{ID}-{stub}/` that contains its own descriptive file `{ID}-{stub}.md` plus one folder per child artifact, so you can drill down milestone -> sprint -> story -> task.

- Milestone folders: `planning/milestones/M1-{stub}/`
- Milestone files: `M1-{stub}/M1-{stub}.md`
- Sprint folders: `M1-{stub}/S1.1-{stub}/`
- Sprint files: `S1.1-{stub}/S1.1-{stub}.md`
- User story folders: `S1.1-{stub}/U1.1.1-{stub}/`
- User story files: `U1.1.1-{stub}/U1.1.1-{stub}.md`
- Task folders: `U1.1.1-{stub}/T1.1.1.1-{stub}/`
- Task files: `T1.1.1.1-{stub}/T1.1.1.1-{stub}.md`
- Deliverables folders: `U1.1.1-{stub}/deliverables/`
- Deliverables: `U1.1.1-{stub}/deliverables/D1-{stub}.md`
- ADRs: `ADR-0001-{stub}.md`
- Review report groups: `RR-0001-{stub}/`
- Review report group summary: `RR-0001-{stub}/RR-0001-{stub}.md`
- Review tasks inside a review group: `RR-0001-{stub}/RT-0001.1-{stub}.md`

A task folder holds the task file plus that task's working records — scoping notes, implementation notes, validation notes, and other execution-time material. The story-level `deliverables/` folder holds outcome artifacts.

## Numbering Rules

- Milestones increment as top-level sequence numbers: `M1`, `M2`, `M3`.
- Sprints are scoped to a milestone: `S1.1`, `S1.2`, `S2.1`.
- User stories are scoped to a sprint: `U1.1.1`, `U1.1.2`, `U1.2.1`.
- Tasks are scoped to a user story: `T1.1.1.1`, `T1.1.1.2`, `T1.1.2.1`.
- Deliverables are scoped to a user story: `D1`, `D2`, `D3`.
- ADRs use a repo-wide zero-padded sequence: `ADR-0001`, `ADR-0002`.
- Review report groups use a repo-wide zero-padded sequence: `RR-0001`, `RR-0002`.
- Review tasks are scoped to a review report group: `RT-0001.1`, `RT-0001.2`.
- Within a given parent, child numbering starts at `1` and increments sequentially.

## ADO Display Key Mapping

Azure DevOps titles may use a shorter display key that drops the milestone segment while preserving the story or task ordering.

- Repo user story key `U1.1.1` maps to ADO display key `US-1.1`
- Repo task key `T1.1.1.1` maps to ADO display key `TK-1.1.1`

Translation rules:

- User stories: `U<milestone>.<sprint>.<story>` -> `US-<sprint>.<story>`
- Tasks: `T<milestone>.<sprint>.<story>.<task>` -> `TK-<sprint>.<story>.<task>`

Reference rules:

- `repo_key` remains the canonical repo identifier in filenames, metadata, and planning relationships.
- `ado_display_key` is the canonical short ADO-facing alias for titles and human reference in board views.
- Either identifier may be referenced in tooling or discussion as long as the translation remains stable and documented here.

## Stub Rules

- Use lowercase kebab-case for `{stub}`.
- Keep the stub short and descriptive.
- Prefer meaning-first names such as `auth-session-timeout` over sentence-like names.
- Do not repeat the artifact type or numeric ID in the stub.
- Keep the filename stable once published unless the title meaningfully changes.

## Relative Reference Rules

Relative references are allowed only inside the active local scope.

- Inside sprint `S1.1`, `U1` means `U1.1.1`.
- Inside user story `U1.1.1`, `T1.1` means `T1.1.1.1`.
- Inside review group `RR-0001`, `RT1` means `RT-0001.1`.

Outside the active scope, use the full absolute ID.

## Deliverable Guidance

- Use `deliverables/` for planning outcome artifacts produced by implementation and validation.
- Deliverables should capture decisions made, evidence gathered, final outcomes, documented gaps, remaining risks, and recommended follow-up work.
- If an acceptance criterion requires a written artifact, that criterion should name the expected repo path explicitly.
- Durable system, setup, operational, or contributor guidance should not default to `deliverables/`; place it in the correct long-term repo documentation path and name that path in the acceptance criterion.

## Usage Guidance

- Planning artifacts always live in the repo that carries `planning/` — in the `workspace` layout that is the workspace repo, never an app repo (`.shared/standards/repo-layout.md`).
- Prefer absolute IDs in filenames, links, cross-document references, and automation metadata.
- Relative references are shorthand for discussion, headings, tables, and current-scope notes.
- Do not mix this scheme with generic IDs such as `STORY-001` or `TASK-011` in new durable artifacts.
- When older artifacts exist with another scheme, do not silently rename them unless the migration is intentional and coordinated.
