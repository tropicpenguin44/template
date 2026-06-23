# Skill: `minimal-change`

## Purpose

Implement one scoped change with a strong bias toward the smallest correct solution: skip speculative work, reuse what already exists, prefer standard or native capabilities, and keep the diff narrow.

## Trigger Conditions

Use this skill when:

- a task is small or medium in scope and over-building is the main risk
- the user asks for the simplest, leanest, or least invasive implementation
- the repo already has patterns, helpers, or platform features that may cover most of the need

Do not use this skill when the user explicitly asks for a broader framework, reusable abstraction, or future-facing extensibility that exceeds the immediate task.

## Inputs

- the scoped task, bug, or requested outcome
- touched files and likely call paths
- acceptance criteria and verification expectations
- existing helpers, dependencies, or platform features relevant to the request

## Supporting Files

- `AGENTS.md`
  Use for repo-wide implementation, verification, and summary expectations.
- `.shared/skills/task-implement/SKILL.md`
  Use for the base single-task execution workflow that this skill narrows.
- `.shared/agents/code-reviewer/SPEC.md`
  Use when the change should receive a normal correctness review after implementation.

## Decision Ladder

Before writing code, stop at the first option that fully satisfies the task:

1. Do not build it if the requirement is speculative or already unnecessary.
2. Reuse an existing repo helper, pattern, or code path instead of creating a parallel one.
3. Prefer the standard library or language built-ins over custom code.
4. Prefer native platform behavior over added application logic where it is sufficient.
5. Prefer an already-installed dependency over adding a new one.
6. Choose the smallest localized diff that solves the real problem.
7. Only then write new code, and keep it minimal.

The ladder applies only after understanding the real flow. Read the affected code paths first. Small but misplaced changes are regressions, not wins.

## Procedure

1. Restate the exact change, scope boundary, and verification plan.
2. Inspect the smallest useful set of files to understand the current path end to end.
3. Look for the highest ladder rung that satisfies the request without weakening correctness, safety, accessibility, or explicitly requested behavior.
4. Fix root cause once when a shared path exists instead of patching symptoms at multiple call sites.
5. Avoid new abstractions, new files, and new dependencies unless the task demonstrably requires them.
6. If you intentionally choose a temporary or bounded simplification, mark it with a concise comment that names the ceiling and the likely upgrade trigger.
7. Leave one focused runnable check behind for non-trivial logic. Trivial one-liners do not need extra test scaffolding.
8. End with what changed, what was intentionally not built, verification performed, and any follow-up trigger for a larger solution.

## Expected Output

A minimal, reviewable change that:

- satisfies the scoped request
- avoids speculative structure
- preserves correctness and required safeguards
- includes the smallest meaningful verification
- clearly states what was intentionally deferred

## Stop Conditions

Stop when the task is solved with the smallest defensible diff and the remaining omitted work is genuinely out of scope rather than unfinished.

Pause and escalate when:

- the smallest solution conflicts with explicit requirements
- the task appears simple but actually needs a broader architectural change
- local context is too incomplete to tell whether a simplification is safe

## Provider Adapter Notes

- Adapters may expose this as a "minimal mode" implementation skill or as the default execution path for small scoped tasks.
- Runtime wrappers should stay thin and point back here instead of copying the ladder into multiple files.
