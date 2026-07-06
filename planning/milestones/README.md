# Planning Milestones

Use this subtree for milestone, sprint, story, and task artifacts once the adopted project begins durable delivery planning.

## Expected Shape

Planning artifacts nest so each level can be drilled into on its own. Every level is a folder named `{ID}-{stub}/` containing its descriptive `.md` plus one folder per child artifact:

- `M1-{stub}/` — one folder per milestone
- `M1-{stub}/M1-{stub}.md` — the milestone file: outcome, exit criteria, sprint index
- `M1-{stub}/S1.1-{stub}/` — one folder per sprint within the milestone
- `M1-{stub}/S1.1-{stub}/S1.1-{stub}.md` — the sprint file: outcome, story index
- `S1.1-{stub}/U1.1.1-{stub}/` — one folder per user story within the sprint
- `U1.1.1-{stub}/U1.1.1-{stub}.md` — the story plan
- `U1.1.1-{stub}/T1.1.1.1-{stub}/` — one folder per task within the story
- `T1.1.1.1-{stub}/T1.1.1.1-{stub}.md` — the task spec
- `U1.1.1-{stub}/deliverables/` — outcome artifacts for the story (`D1-{stub}.md`)

## Task Folders Versus Deliverables

Use each task folder for execution records that help the team do the work and preserve working context while the task is in flight: scoping notes, task breakdowns, implementation notes, validation notes.

Use the story's `deliverables/` folder for outcome artifacts produced by implementation and validation, including decisions made, evidence gathered, final outcomes, documented gaps, remaining risks, and recommended follow-up work.

If an acceptance criterion requires a document, review, runbook, inventory, planning artifact, or other written output, that same acceptance criterion should name the expected repo path explicitly.

Planning outcome artifacts should default to `deliverables/`, while durable system, setup, operational, or contributor guidance should live in the appropriate long-term repo documentation path instead.

Do not keep sample milestone, sprint, story, or task artifacts in the template. Add only real project work items.

Use the naming rules in [`.shared/standards/planning-artifact-naming.md`](../../.shared/standards/planning-artifact-naming.md).
