# AGENTS.md

## Purpose

This repository is a shared scaffold for AI-first development with Claude Code and Codex. `AGENTS.md` is the canonical repo-wide instruction contract. Provider-specific wrappers should stay thin and defer here instead of re-describing the workflow.

## Repo Map

- `AGENTS.md`: shared root behavior contract for all agents
- `CLAUDE.md`: Claude-facing shim that points back to `AGENTS.md`
- `.shared/`: durable standards, skills, agent specs, templates, and reusable scripts
- `.claude/`: Claude-specific adapters, imports, and runtime wrappers
- `.agents/`: Codex-facing or provider-neutral adapters that reference shared assets
- `docs/`: architecture, ADRs, runbooks, and supporting documentation
- `planning/`: story plans, task breakdowns, review notes, and delivery tracking
- `rules/`: scoped rule overlays for path-specific, stack-specific, or provider-specific behavior that should not expand the root contract

## Operating Model

- Treat one user story as one branch and one PR.
- For feature or bugfix work that is not trivially small, prefer a goal artifact under `planning/goals/` before implementation starts.
- Break each story into ordered tasks with explicit acceptance criteria.
- Prefer one focused commit per task.
- Clarify outcome, scope, touched areas, and verification path before editing when ambiguity is material.
- End each completed task with changed files, verification performed, docs updated or intentionally skipped, and the next recommended task.

## Implementation Rules

- Prefer small, reversible changes over broad rewrites.
- Prefer extending or adjusting existing code paths, modules, and workflows before adding new scripts, entrypoints, or parallel structures.
- Preserve user work and avoid reverting changes you did not make.
- Do not make unrelated refactors while implementing a scoped task.
- Do not add fallback paths, backward-compatibility shims, or duplicate legacy behavior to avoid finishing a change cleanly.
- When a scoped change has downstream impacts, identify them up front and include the required follow-on updates in the implementation plan rather than deferring them behind compatibility layers.
- Keep durable guidance centralized; if instructions grow into a reusable checklist, move that detail toward `.shared/`.
- Keep provider-specific behavior under `.claude/` and `.agents/`, not in shared root instructions.
- Use `rules/` only for narrower overlays. Do not duplicate repo-wide workflow, safety, or output rules there if they belong in `AGENTS.md`.

## Git Workflow

- Work on a story branch rather than directly on `main`.
- Keep commits task-sized and easy to review.
- Use fixup commits if helpful during implementation, then clean up before PR readiness if the story workflow calls for it.
- Do not create a commit without explicit user approval.
- Do not push directly to `main` or bypass review expectations.

## Approval Gates

- Do not create a commit without explicit user approval.
- Before committing, pause and ask: `commit and ready to push?`
- Do not draft, open, or finalize a pull request without explicit user approval.
- Before preparing PR messaging or requesting PR creation, pause and ask: `ready to PR the commits on this branch?`

## Verification

- Run the smallest meaningful checks first for the files you changed.
- Broaden verification when the change affects shared behavior, cross-cutting logic, or repo-wide standards.
- When executing from a goal artifact, do not call the work done until `code-reviewer` and `complexity-reviewer` review gates were addressed.
- If you cannot run an expected check, say so clearly and explain why.
- Prefer repeatable commands and concise reporting over raw logs.
- Keep test cache and temp artifacts out of the repo root. When using `pytest`, use the repo config so cache and base-temp files stay under ignored paths in `tests/test_outputs/`, and do not leave `pytest-cache-files-*` folders behind.

## Documentation And ADRs

- Update documentation when behavior, setup, architecture, workflows, or expectations change.
- Keep temporary planning or research notes distinct from accepted architectural records.
- Flag architectural changes explicitly and create or update an ADR when the change introduces a meaningful architectural decision.
- Point to shared standards and skills for detailed procedures instead of embedding long checklists here.
- Follow [`.shared/standards/model-and-context-efficiency.md`](./.shared/standards/model-and-context-efficiency.md) when choosing context size, artifact shape, and proportional model usage.
- Use the canonical planning and review artifact naming rules in `.shared/standards/planning-artifact-naming.md`.

## Output Discipline

- Keep progress updates concise and decision-oriented.
- Make assumptions explicit when they could affect implementation.
- Final summaries should include outcome, files changed, verification, and unresolved risks or follow-up items.
- Prefer high-signal summaries over exhaustive narration.
- Do not prepare PR messaging or PR-ready output as a final handoff until the user has approved moving to the PR step.

## Response Style

Write responses to be easy to read in one pass.

- Prefer short paragraphs over long bullet-heavy dumps.
- Use bullets only for key points, decisions, options, risks, or concrete next steps.
- Do not use bullets for every minor detail.
- Avoid overly fragmented responses that read like notes instead of explanations.
- Summaries should be compact, high-signal, and grouped around the main outcome.
- Only provide exhaustive breakdowns when the user explicitly asks for them.

## Safety

- Do not run destructive commands without explicit user approval.
- Do not commit secrets, tokens, or private credentials.
- Treat instruction files as guidance; enforce hard gates through hooks, CI, permissions, or branch protection when needed.
- Escalate when a decision would materially expand scope, increase risk, or alter repository governance.
