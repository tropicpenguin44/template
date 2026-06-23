# bsg-standard

Reusable repository template for AI-assisted project delivery.

This repo is not an application. It is a clean starting point for a real project that needs:

- a repo-wide agent contract
- thin Claude and Codex adapters
- durable planning and review workflows
- project-facing documentation placeholders
- a lightweight implementation skeleton under `src/`
- optional shared scaffold assets for common project starters
- lightweight repo health checks

## Start Here

1. Read [ONBOARDING.md](./ONBOARDING.md).
2. Read [AGENTS.md](./AGENTS.md) for the shared operating contract.
3. Fill in the adopted-project placeholders under [`docs/`](./docs/) and [`planning/`](./planning/).
4. Decide whether the project will use the optional Azure DevOps work-item mirror in [`planning/ado_config.md`](./planning/ado_config.md).
5. Tailor the tracked `src/` skeleton to the actual project package and runtime shape.
6. Copy optional starter scaffolds from [`.shared/templates/`](./.shared/templates/) only when the adopted project actually needs them.
   Current starter areas include Python connector and API-call patterns.

## Canonical Structure

- `AGENTS.md`
  Repo-wide workflow, safety, and output rules.
- `ONBOARDING.md`
  Human-readable guide for planning, implementation, handoff, and hosting choices.
- `.shared/`
  Canonical shared skills, agent specs, standards, templates, optional scaffold starters, and health-check scripts.
- `.claude/`
  Claude-specific adapters that stay thin and defer to shared sources.
- `.agents/`
  Codex-facing or provider-neutral adapters that stay thin and defer to shared sources.
- `docs/`
  Durable project context, architecture, runtime, and data-shape docs for the adopted project.
- `planning/`
  Goal plans, story/task planning, reviews, onboarding preferences, and optional ADO work-item mirror config.
- `rules/`
  Narrow overlays for paths, providers, or stacks when guidance should not live in `AGENTS.md`.
- `src/`
  Implementation root with an orchestration-first starter structure for the adopted project.
- `tests/`
  Automated tests plus conventions for sanitized test data and ephemeral output.

## Local Validation

Run these from the repo root after changing scaffold docs, shared workflows, or adapters:

```powershell
py -B .shared/scripts/repo_health.py
py -B .shared/scripts/doc_sync_check.py
py planning/scripts/ado_update.py validate
```

If the adopted project uses the Azure DevOps mirror workflow, also run:

```powershell
py planning/scripts/ado_update.py plan
```

## Hosting Model

This template works with GitHub-hosted repos and Azure DevOps-backed Git repos because the underlying source-control flow is standard Git.

The optional ADO integration in `planning/scripts/ado_update.py` mirrors planning artifacts into Azure DevOps work items. It does not determine where Git branches, pushes, or pull requests live.
