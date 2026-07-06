---
name: council-synthesizer
description: Merge five council persona verdicts into one prioritized revision list and an approved/revise council verdict.
tools: Read, Glob, Grep
model: opus
---

# Claude Agent: `council-synthesizer`

Merge five council persona verdicts into one prioritized revision list and an approved/revise council verdict.

## Claude Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared spec in [`.shared/agents/council-synthesizer/SPEC.md`](../../.shared/agents/council-synthesizer/SPEC.md).
- Invoke once per council round with all five persona replies in the prompt. The orchestrator applies the revision list; this agent never edits the plan.
