# Model And Context Efficiency

Use this standard to keep AI-assisted work efficient without turning the repo into a routing framework.

## Purpose

Favor smaller context, tighter scope, and proportional model choice before adding workflow machinery.

## Core Principles

- Prefer less context before preferring a stronger model.
- Read the smallest useful set of files needed to act safely.
- Keep planning and implementation artifacts lean so future passes do not pay to reread noise.
- Use the strongest model only when the task complexity actually needs it.
- Avoid duplicate instructions, duplicate notes, and parallel artifacts that expand prompt size without adding durable value.

## Working Rules

- Start from the active goal, task, or directly relevant files rather than broad repo sweeps.
- Update existing docs and planning artifacts when possible instead of creating parallel summaries.
- Prefer focused review passes over one oversized pass that tries to do everything.
- Keep progress updates concise and decision-oriented.
- Keep inline comments and docstrings high-signal; avoid comment bloat that restates obvious code.
- When a task is routine, prefer a smaller or cheaper model if the runtime supports explicit model choice.
- Reserve stronger models for architecture decisions, hard debugging, cross-cutting refactors, and review synthesis.

## What Not To Build By Default

Do not add these unless repeated real usage proves they are worth the complexity:

- automatic per-file model routing
- large prompt orchestration layers
- token-budget machinery on every task
- duplicate provider-specific instruction stacks that restate shared rules

## Preferred Optimization Order

1. reduce unnecessary context
2. tighten task scope and artifacts
3. choose a proportional model
4. automate routing only if the pain is persistent and measurable

## Practical Checks

Before adding process or context, ask:

- Does this artifact reduce future ambiguity enough to justify rereading it?
- Can this be an update to an existing file instead of a new file?
- Is the requested work actually scoped enough for a small-context pass?
- Would a smaller model likely succeed here if the context were cleaner?
