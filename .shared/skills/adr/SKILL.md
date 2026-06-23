# Skill: `adr`

## Purpose

Create or update an Architecture Decision Record that explains an architectural choice, its boundaries, and its consequences in a reusable format.

## Trigger Conditions

Use this skill when:

- a task or PR introduces or changes an architectural decision
- the ADR policy says a change crosses an architecture, contract, persistence, integration, security, or irreversible-tradeoff boundary
- a reviewer or teammate needs durable rationale beyond code comments or a PR summary

Do not use this skill for ordinary implementation notes, bug fixes, or local refactors that do not change architectural intent.

## Inputs

- decision title and short summary
- related story, task, branch, or PR context
- the affected modules, docs, workflows, or integrations
- the decision drivers, constraints, and alternatives
- any existing ADRs that this decision extends, replaces, or conflicts with

## Supporting Files

- `.shared/standards/adr-policy.md`
  Use as the gate for deciding whether an ADR is required and what it must cover.
- `.shared/standards/templates/adr-template.md`
  Use as the default structure for the ADR body.
- `.shared/standards/planning-artifact-naming.md`
  Use for canonical ADR filenames and related planning artifact references.
- `docs/current_architecture.md`
  Update when the accepted decision changes the implemented architecture description.
- `docs/runtime_runbook.md`
  Update when the decision changes operational steps, setup, or support behavior.

## Procedure

1. Confirm the decision scope and why durable rationale is needed now.
2. Check whether an ADR already exists that should be updated instead of creating a new one.
3. Capture the decision drivers:
   - problem being solved
   - constraints and assumptions
   - rejected alternatives and why they lost
4. Draft or update the ADR using the shared template.
5. Ensure the ADR states the boundary of the decision so future work can tell what is and is not covered.
6. Link the related story, PR, and impacted docs.
7. Update adjacent docs when the ADR changes architecture, runbook, or contributor expectations.
8. Call out follow-up work that must happen for the decision to be fully realized.

## Expected Output

An ADR artifact that includes:

- decision context and chosen approach
- explicit consequences and follow-up work
- alternatives considered
- links to the related implementation and docs

## Stop Conditions

Stop when:

- the ADR captures the real architectural tradeoff clearly enough for future readers
- impacted docs were updated or explicitly flagged for follow-up

Pause and escalate when:

- the decision is still unresolved
- multiple unrelated decisions are being forced into one ADR
- the needed rationale cannot be recovered from the available context

## Provider Adapter Notes

- Adapters may expose this as `/adr-new` or `/adr-update`.
- Provider-specific file creation mechanics or frontmatter belong in adapters, not here.
