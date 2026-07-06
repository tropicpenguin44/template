# Document Authority

Use this document to define where project information should live so contributors do not create competing sources of truth.

## Project Sources Of Truth

- Project summary, goals, non-goals, and success criteria:
  `docs/project_brief.md`
- Business context, stakeholders, vocabulary, and workflows:
  `docs/project_context.md`
- Implemented system architecture and boundaries:
  `docs/current_architecture.md`
- Runtime operations, validation, and incident handling:
  `docs/runtime_runbook.md`
- Durable data contracts and schema definitions:
  `docs/schemas.md`
- Architecture decisions and rationale:
  `docs/adr/`
- Delivery planning, goals, and review artifacts:
  `planning/`
- Repository layout and app-repo manifest:
  `planning/repos.md`
- Project onboarding preferences and team metadata:
  `planning/project_onboarding.md`

## Usage Rules

- Update the authoritative document instead of repeating the same information in multiple places.
- Keep `docs/` focused on durable project knowledge rather than temporary delivery notes.
- Put sprint, task, review, and execution tracking in `planning/`, not in `docs/`.
- If a document changes the system's architecture, update `docs/current_architecture.md` and add or update an ADR when needed.
- If two documents disagree, reconcile them immediately instead of letting both remain in circulation.
