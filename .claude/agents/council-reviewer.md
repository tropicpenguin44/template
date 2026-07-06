---
name: council-reviewer
description: Review a plan artifact through one assigned council persona and return a verdict with concrete objections.
tools: Read, Glob, Grep
model: sonnet
---

# Claude Agent: `council-reviewer`

Review a plan artifact through one assigned council persona and return a verdict with concrete objections.

## Claude Runtime Notes

- Treat [AGENTS.md](../../AGENTS.md) as the root repo contract.
- Follow the canonical shared spec in [`.shared/agents/council-reviewer/SPEC.md`](../../.shared/agents/council-reviewer/SPEC.md).
- Dispatch five instances in parallel, one persona each, at pipeline council gates. Pass the persona charter and plan path in the prompt.
