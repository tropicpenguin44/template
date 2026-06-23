# Planning Milestones

Use this subtree for milestone, sprint, story, and task artifacts once the adopted project begins durable delivery planning.

## Expected Shape

- sprint-level groupings under `planning/milestones/sprints/`
- story folders under `planning/milestones/sprints/user-stories/`
- numbered workstream folders under each story, such as `5.1-{slug}/`, for scoping notes, task breakdowns, implementation notes, validation notes, and other working records
- a `deliverables/` folder under each story for implementation and validation outcome artifacts

## Workstreams Versus Deliverables

Use numbered workstream folders for execution records that help the team do the work, coordinate tasks, and preserve working context while the story is in flight.

Use `deliverables/` for outcome artifacts produced by implementation and validation, including decisions made, evidence gathered, final outcomes, documented gaps, remaining risks, and recommended follow-up work.

If an acceptance criterion requires a document, review, runbook, inventory, planning artifact, or other written output, that same acceptance criterion should name the expected repo path explicitly.

Planning outcome artifacts should default to `deliverables/`, while durable system, setup, operational, or contributor guidance should live in the appropriate long-term repo documentation path instead.

Use the naming rules in [`.shared/standards/planning-artifact-naming.md`](../../.shared/standards/planning-artifact-naming.md).
