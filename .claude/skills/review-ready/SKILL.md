---
name: review-ready
description: Assess whether a task or story is ready for review by checking verification, docs hygiene, and reviewer-facing summary quality.
allowed-tools:
  - Read
  - Glob
  - Grep
  - LS
  - Bash
---

# Claude Skill: `review-ready`

Use this wrapper when implementation is complete enough to package for review and the remaining question is readiness, not missing code.

## Claude Runtime Notes

- Use [AGENTS.md](../../../AGENTS.md) for repo-wide verification and summary expectations.
- Follow the canonical readiness workflow in [`.shared/skills/review-ready/SKILL.md`](../../../.shared/skills/review-ready/SKILL.md).
- Keep reporting findings-first when blocking gaps remain.
- Draft reviewer-facing output from the shared templates rather than creating a Claude-specific checklist.

## Tool Permissions

- Read code, docs, plans, diffs, and tests needed to judge readiness.
- Use `Bash` for concise verification or diff inspection commands when needed.
- Do not edit implementation files unless the user explicitly pivots from readiness review back into fix work.
