# AGENTS.md

Canonical instruction contract for every agent in this repo (Claude Code and Codex). Provider wrappers stay thin and defer here.

This repository is a template for AI-first delivery. Work flows through five pipelines — `project-implementation`, `feature-implementation`, `bugfix-remediation`, `maintenance-remediation`, `release-readiness` — described in [pipeline-howto.md](./pipeline-howto.md), which also carries the pathway selection table. Canonical skills and agent specs live in `.shared/`; `.claude/` and `.agents/` hold thin adapters; durable knowledge in `docs/`; delivery state in `planning/`; narrow overlays in `rules/`.

## Workflow

- One story = one branch = one PR. One task = one commit. In the `workspace` repo layout this applies per touched app repo, and planning artifacts always commit in the workspace repo — layout is declared in `planning/repos.md`, rules in `.shared/standards/repo-layout.md`.
- Non-trivial work starts from a story plan with acceptance criteria, not ad hoc edits.
- After changing scaffold docs, shared workflows, or adapters, validate:

```
py -B .shared/scripts/repo_health.py
py -B .shared/scripts/doc_sync_check.py
py -B -m pytest
```

- If the project uses the ADO mirror: `py planning/scripts/ado_update.py validate` (and `plan` before `apply`).

## Implementation Rules

- Make the smallest correct change; extend existing code paths before adding parallel scripts, helpers, or entrypoints.
- No unrelated refactors inside a scoped task.
- No backward-compatibility shims to avoid finishing a change: identify downstream impacts up front and include them.
- Run the smallest meaningful verification first; broaden only when shared behavior changed. Never claim verification that did not run.
- Keep pytest cache and temp output under ignored paths (`tests/test_outputs/`); run pytest with `-B`.

## Approval Gates

- An explicitly invoked pipeline is its own approval: after its user gates pass (scope or charter approval), it commits, updates ADO, pushes, and opens the PR at its prescribed stages without further prompts.
- Outside a pipeline: ask before creating a commit, and ask again before opening a PR.
- Always: no destructive commands without approval, no secrets in commits, no pushing directly to `main`, no force-push over published history.

## Documentation

- Update the authoritative doc per [docs/document_authority.md](./docs/document_authority.md) instead of adding parallel summaries.
- Architectural decisions get an ADR (`adr` skill, policy in `.shared/standards/adr-policy.md`).
- Planning artifacts follow `.shared/standards/planning-artifact-naming.md`.

## Output

- Lead with the outcome; keep updates short and decision-oriented.
- Final summaries: outcome, files changed, verification, unresolved risks.
- Make assumptions explicit when they could change the implementation.

## Corrections

When the user corrects agent behavior, add the smallest durable rule that prevents the repeat — here for repo-wide behavior, in the relevant `.shared/` spec for role behavior. Keep this file lean: cut any rule that stops earning its place.
