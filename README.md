# bsg-standard

Reusable repository template for AI-assisted project delivery.

This repo is not an application. It is a clean starting point for a real project that needs:

- a repo-wide agent contract
- thin Claude and Codex adapters
- durable planning and review workflows
- a choice of repo layout: single repo, or a workspace with nested app repos (e.g. separate frontend and backend repos) sharing one planning and governance surface
- project-facing documentation placeholders
- a lightweight implementation skeleton under `src/`
- optional shared scaffold assets for common project starters
- lightweight repo health checks

## Start Here

1. Read [ONBOARDING.md](./ONBOARDING.md).
2. Read [AGENTS.md](./AGENTS.md) for the shared operating contract.
3. Read [pipeline-howto.md](./pipeline-howto.md) — the five delivery pipelines (`/project-implementation`, `/feature-implementation`, `/bugfix-remediation`, `/maintenance-remediation`, `/release-readiness`) are how work gets done in adopted repos.
4. For a new project, run `/project-implementation` with your brief; it scaffolds the repo, fills the placeholders under [`docs/`](./docs/) and [`planning/`](./planning/), and sets up the optional Azure DevOps mirror ([`planning/ado_config.md`](./planning/ado_config.md)).
5. Copy optional starter scaffolds from [`.shared/templates/`](./.shared/templates/) only when the adopted project actually needs them.

## Canonical Structure

- `AGENTS.md`
  Repo-wide workflow, safety, and output rules.
- `pipeline-howto.md`
  Operator's guide to the five delivery pipelines, their stages, user gates, and per-role model matrix.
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
  Goal plans, story/task planning, reviews, onboarding preferences, the repo-layout manifest (`planning/repos.md`), and optional ADO work-item mirror config.
- `rules/`
  Narrow overlays for paths, providers, or stacks when guidance should not live in `AGENTS.md`.
- `src/`
  Implementation root with an orchestration-first starter structure for the adopted project (single-repo layout).
- `apps/`
  Present only in the workspace layout: nested application repos (e.g. separate frontend and backend repos), each its own Git repo and remote, gitignored here. See [`.shared/standards/repo-layout.md`](./.shared/standards/repo-layout.md).
- `tests/`
  Automated tests plus conventions for sanitized test data and ephemeral output.

## Setup

The health-check scripts run on a plain Python 3.10+ install. The ADO planning tooling and the test suite need the dependencies in `requirements.txt`:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Local Validation

Run these from the repo root after changing scaffold docs, shared workflows, or adapters:

```powershell
py -B .shared/scripts/repo_health.py
py -B .shared/scripts/doc_sync_check.py
py -B -m pytest
```

If the adopted project uses the optional Azure DevOps mirror workflow, also run:

```powershell
py planning/scripts/ado_update.py validate
py planning/scripts/ado_update.py plan
```

## Hosting Model

This template works with GitHub-hosted repos and Azure DevOps-backed Git repos because the underlying source-control flow is standard Git.

The optional ADO integration in `planning/scripts/ado_update.py` mirrors planning artifacts into Azure DevOps work items. It does not determine where Git branches, pushes, or pull requests live.
