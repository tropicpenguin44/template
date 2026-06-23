# ADR Policy

## Purpose

Define when this repo should create or update an Architecture Decision Record so architectural intent stays durable, reviewable, and discoverable.

## Default Rule

Create a new ADR or update an existing ADR when a change introduces, reverses, or materially narrows a decision that affects how the system is structured, operated, or constrained.

If a change only implements an already accepted decision without changing its boundaries, link the existing ADR instead of writing a new one.

## ADR Triggers

An ADR is required when the change makes or changes a decision in any of these categories:

- architecture or runtime boundaries between major components, services, agents, or workflows
- cross-module contracts, shared interfaces, ownership boundaries, or extension patterns
- persistence, storage, schema, migration, retention, or data-shape strategy
- external integrations, third-party dependencies, vendor choices, or system-of-record decisions
- security boundaries, trust zones, identity flows, secret handling, or approval gates
- irreversible or high-cost tradeoffs where reversing later would be expensive, risky, or disruptive

## Strong ADR Signals

Treat the following as strong signals that an ADR is likely needed:

- a new top-level directory, subsystem, entrypoint, or repo-wide workflow appears
- multiple modules must coordinate around a new shared contract
- a change alters how data is stored, named, versioned, or migrated
- a new external API, SaaS, queue, database, or auth boundary is introduced
- a reviewer would reasonably ask "why this approach instead of the obvious alternative?"
- the team will likely need the rationale months later to extend or challenge the decision

## Usually Not ADR-Worthy

These changes usually do not need a new ADR unless they materially alter an existing decision:

- local refactors inside an established architecture
- straightforward bug fixes
- test-only changes
- copy edits or documentation cleanup
- implementation detail swaps that preserve the same architecture and tradeoffs

## Workflow

1. Run the architecture decision check when a task or PR changes shared behavior, repo structure, contracts, storage, integrations, or security boundaries.
2. If the check says an ADR is needed:
   - create or update an ADR using `.shared/standards/templates/adr-template.md`
   - place accepted ADRs under `docs/adr/`
   - name new ADR files using `.shared/standards/planning-artifact-naming.md`
   - link the related story, PR, and impacted docs
3. Update affected documentation surfaces, especially `docs/current_architecture.md`, `docs/runtime_runbook.md`, and any authority or workflow docs touched by the decision.
4. If no ADR is created, record the reason in the task summary, review notes, or doc hygiene report.

## Minimum ADR Content

Each ADR should capture:

- the problem and forcing context
- the chosen decision and its boundaries
- consequences and follow-up work
- alternatives considered
- links to the story, PR, and related docs

## Review Expectation

PR readiness should treat a missing ADR as a blocking documentation gap when the change matches one or more ADR triggers above.
