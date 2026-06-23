# Goal Plans

Use this folder for durable goal documents that scope a feature, bugfix, or other bounded implementation request before coding starts.

## Purpose

A goal plan is the handoff artifact between planning mode and goal execution mode. It should be specific enough that implementation can proceed without re-planning the request from scratch.

## Naming

- `G-0001-{stub}.md`
- `G-0002-{stub}.md`

Use the canonical naming rules in [`.shared/standards/planning-artifact-naming.md`](../../.shared/standards/planning-artifact-naming.md).

## Minimum Contents

Each goal plan should include:

- clear scope and non-goals
- proposed implementation
- review items
- blockers and dependent workstreams
- acceptance criteria
- definition of done
- execution recommendation

## Execution Model

The expected repo flow for this artifact is:

1. create or update a goal plan
2. execute the scoped goal
3. satisfy review and documentation gates
4. draft commit and PR messaging from the repo templates
