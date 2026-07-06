# Current Architecture

Use this document to describe the implemented system as it exists today.

## System Summary

- Primary product or runtime surface:
- Core outcome the system produces:
- Main entrypoints:
- Primary integrations:

## Architectural Boundaries

- Interface layer:
  APIs, CLIs, event consumers, schedulers, or other external entrypoints.
- Orchestration layer:
  The workflows that coordinate multi-step business behavior.
- Service layer:
  Reusable business services, integration adapters, and operational helpers.
- Data and contract layer:
  Schemas, persistence boundaries, models, and message contracts.

## Major Flows

For each important flow, capture:

1. Trigger
2. Orchestration path
3. Key dependencies
4. Persistence or side effects
5. Output or user-visible result

## Deployment Shape

- Environments:
- Compute or hosting model:
- Scheduling or event model:
- Configuration and secret sources:

## Operational Constraints

- Availability expectations:
- Performance constraints:
- Risk-sensitive areas:
- Known failure modes:

## Change Notes

Update this document when runtime boundaries, ownership lines, or major flow shapes materially change.
