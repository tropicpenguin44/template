# Skill: `goal-execute`

## Purpose

Execute an approved goal document end to end: implement the scoped change, keep the planning artifact current, satisfy review gates, update docs, and prepare commit and PR messaging.

## Trigger Conditions

Use this skill when:

- an approved goal document already exists under `planning/goals/`
- a user wants a goal implementation loop rather than ad hoc coding
- the work should finish with verification, review evidence, docs, and reviewer-facing artifacts

Do not use this skill when the planning artifact is still too vague to implement safely.

## Inputs

- goal document path or goal id
- approved scope, acceptance criteria, and definition of done
- relevant repo context from `AGENTS.md`, `docs/`, `planning/`, and touched code paths

## Supporting Files

- `.shared/skills/minimal-change/SKILL.md`
  Use as the default implementation bias unless the goal clearly needs a broader change.
- `.shared/skills/task-implement/SKILL.md`
  Use when a scoped sub-task needs a more explicit single-task execution path.
- `.shared/skills/review-ready/SKILL.md`
  Use to package the result for reviewer handoff once implementation is complete.
- `.shared/skills/doc-sync/SKILL.md`
  Use when documentation updates are required before the goal is considered done.
- `.shared/agents/code-reviewer/SPEC.md`
  Use for the required correctness and regression review gate.
- `.shared/agents/complexity-reviewer/SPEC.md`
  Use for the required simplification review gate.
- `.shared/standards/templates/goal-plan-template.md`
  Use to keep the goal artifact updated with execution evidence and final status.
- `.shared/standards/templates/pr-template.md`
  Use to structure the PR body draft.
- `.shared/standards/templates/commit-message-template.txt`
  Use as the commit message template shape.
- `.github/pull_request_template.md`
  Use as the repo-facing PR template shape.
- `AGENTS.md`
  Use for implementation, verification, documentation, and summary expectations.

## Procedure

1. Read the goal document fully before editing code.
2. Restate the approved scope, non-goals, acceptance criteria, and definition of done.
3. Choose the narrowest safe implementation path:
   - default to `minimal-change`
   - use `task-implement` style execution when the goal needs a clearly bounded sub-step
4. Implement the change without expanding scope beyond the goal document.
5. Run the smallest meaningful verification first, then broaden only if shared behavior changed.
6. Update the goal document with implementation notes, verification evidence, and any scope clarifications that emerged during execution.
7. Run or invoke the required review gates:
   - `code-reviewer`
   - `complexity-reviewer`
8. Resolve review findings or record why a finding is intentionally accepted. A goal is not done while unresolved blocking findings remain.
9. Update required docs, or explicitly record why no doc update was needed.
10. Draft:
   - the commit message using `.shared/standards/templates/commit-message-template.txt`
   - the PR body using `.github/pull_request_template.md` or `.shared/standards/templates/pr-template.md`
11. Mark the goal complete only when the acceptance criteria and definition of done are both satisfied.

## Expected Output

A completed goal state that includes:

- implemented code or doc changes
- updated goal document with completion evidence
- verification results
- correctness and complexity review evidence
- updated docs or explicit no-doc rationale
- commit message draft
- PR body draft

## Stop Conditions

Stop when the scoped goal is implemented, reviewed, documented, and packaged for commit and PR handoff.

Pause and escalate when:

- implementation would cross the documented scope boundary
- the goal document is too incomplete to execute safely
- review findings or missing context reveal a larger architectural change
