# Skill: `architecture-decision-check`

## Purpose

Detect whether a task, branch, or PR introduces or changes an architectural decision so ADR work is handled before review readiness drifts.

## Trigger Conditions

Use this skill when:

- a scoped task touches shared structure, contracts, storage, integrations, or security boundaries
- a user asks whether ADR follow-up is needed
- work is approaching PR readiness and architectural documentation needs a final check

This skill is intentionally lightweight and can be used before implementation, during a task, or during review preparation.

## Inputs

- task, branch, or PR scope
- changed files or planned touched areas
- a short summary of the intended behavior change
- any known architectural constraints or existing ADRs

## Supporting Files

- `.shared/standards/adr-policy.md`
  Use as the primary decision rubric.
- `.shared/standards/templates/adr-template.md`
  Use when the check concludes an ADR should be created or updated.
- `.shared/standards/documentation-hygiene.md`
  Use to identify follow-on docs that should change alongside the ADR decision.
- `AGENTS.md`
  Use for repo-wide expectations around documentation, architecture, and PR readiness.

## Procedure

1. Restate the change scope in one or two lines.
2. Compare the change against the ADR trigger categories:
   - architecture or runtime boundaries
   - cross-module contracts
   - persistence or schema strategy
   - external integrations or vendor choices
   - security boundaries or approval gates
   - irreversible or high-cost tradeoffs
3. Check for strong ADR signals such as new top-level structure, new shared contracts, new storage choices, or new integration boundaries.
4. Decide one of three outcomes:
   - no ADR needed
   - update an existing ADR
   - create a new ADR
5. Record a short rationale for the decision, even when the answer is no.
6. If an ADR is needed, identify the companion docs that should be updated in the same workflow.
7. Surface the result before the task is called complete or the PR is marked ready.

## Expected Output

A concise decision check that includes:

- outcome: no ADR, update ADR, or create ADR
- the trigger or rationale behind that outcome
- linked follow-up docs or artifacts

## Stop Conditions

Stop when:

- the ADR need is explicit enough that implementation or review can proceed confidently

Pause and escalate when:

- the change spans multiple architectural decisions
- the scope is too unclear to judge safely
- the repo seems to be missing the architectural artifact that should already exist

## Provider Adapter Notes

- Adapters may run this as part of task start, task finish, or review-ready workflows.
- The durable trigger checklist should remain in the shared ADR policy rather than duplicated in wrappers.
