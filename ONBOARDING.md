# Onboarding

Use this file in two situations:

1. adopting the template for a new project
2. onboarding a contributor or agent onto an already adopted project

## Repo Philosophy

This repo is built around a small set of operating principles.

### 1. Goal-Driven Delivery

Work should start from a bounded goal, story, or task rather than from ad hoc coding. Planning artifacts in `planning/` exist so scope, acceptance criteria, verification, and handoff expectations are explicit before implementation begins.

### 2. Dual-Agent Separation Of Duties

The repo expects a separation between execution-oriented work and review-oriented work. The `implementer` and `test-engineer` roles drive implementation, while `code-reviewer`, `complexity-reviewer`, `frontend-verifier`, and `db-verifier` provide independent critique and evidence. The pipelines enforce that separation stage by stage.

### 3. Minimal, Well-Scoped Changes

Implementation should prefer the smallest safe change that solves the real problem. The repo is intentionally biased against broad rewrites, duplicate paths, compatibility shims, and opportunistic cleanup that expands scope without earning it.

### 4. Canonical Shared Workflows

Reusable process logic should exist once in `.shared/`. Provider-specific surfaces under `.claude/` and `.agents/` are adapters, not alternate sources of truth. This keeps planning, implementation, review, and reporting consistent across tools.

### 5. Clear Boundaries Between Project Knowledge, Planning, And Code

- `docs/` holds durable project knowledge.
- `planning/` holds delivery and review state.
- `src/` holds implementation code (single-repo layout).
- `apps/` holds nested application repos (workspace layout).
- `tests/` holds automated verification.

That separation is meant to keep the repo understandable, auditable, and easier for both humans and agents to navigate.

## Core Model

This repo separates work into a few clear surfaces:

- `docs/`
  Durable project knowledge such as project brief, context, architecture, runtime operations, and schemas.
- `planning/`
  Delivery artifacts such as goals, stories, tasks, reviews, and onboarding preferences.
- `src/`
  Implementation code, with `orchestration/` as the main workflow composition layer (single-repo layout).
- `apps/`
  In the workspace layout, the nested app repos — each its own Git repo with its own remote, gitignored by this repo. Layout rules: [`.shared/standards/repo-layout.md`](./.shared/standards/repo-layout.md).
- `.shared/`
  Canonical reusable skills, agent specs, standards, and templates.
- `.claude/` and `.agents/`
  Thin provider adapters that point back to the canonical shared sources.

## Adopt The Template

### 0. Copy The Template Into A New Repo

When adopting this scaffold in Azure DevOps, create a new target repo for the real project and copy this template's contents into it rather than cloning this repo and continuing from its Git history.

The goal is to start the adopted project as its own repository with its own remote, branches, PRs, and audit trail, while still inheriting the scaffold structure and files. In practice, copy the working tree contents, do not carry forward the source repo's `.git` directory, and then make the first commit in the new ADO repo as the project-specific starting point.

### 1. Choose The Repo Layout

Declare the layout in [planning/repos.md](./planning/repos.md); the rules live in [`.shared/standards/repo-layout.md`](./.shared/standards/repo-layout.md).

- **`single`** (default): this repo is the application — code in `src/`, nothing else to configure. Right whenever one repo can hold the whole system.
- **`workspace`**: application code must live in its own repo(s) — the common case being a separate frontend repo and backend repo. This repo becomes a thin workspace holding governance, `planning/`, and `docs/` once, instead of duplicating them per app repo. Create each app repo under `apps/<name>/` seeded from [`.shared/templates/app-repo/`](./.shared/templates/app-repo/), register it in the manifest, and delete the unused `src/` skeleton. The layout works with a single app repo too, when planning should be tracked separately from the code.

Sharing planning with contributors: the workspace repo is a normal Git repo — give it its own remote and push it, and planning, docs, and governance travel with normal Git history and PRs. Collaborative teams that want planning changes reviewed set `workspace_flow: branch-pr` in the manifest.

### 2. Read The Canonical Surfaces

- [AGENTS.md](./AGENTS.md) for the repo-wide working contract
- [docs/document_authority.md](./docs/document_authority.md) for where durable information belongs
- [src/README.md](./src/README.md) for the implementation layout
- [tests/README.md](./tests/README.md) for test conventions

### 3. Fill In The Project Placeholders

Update these before active delivery starts:

- [docs/project_brief.md](./docs/project_brief.md)
- [docs/project_context.md](./docs/project_context.md)
- [docs/current_architecture.md](./docs/current_architecture.md)
- [docs/runtime_runbook.md](./docs/runtime_runbook.md)
- [docs/schemas.md](./docs/schemas.md) when the project owns durable data contracts
- [planning/project_onboarding.md](./planning/project_onboarding.md)

### 4. Decide Whether ADO Mirroring Is In Scope

If the project will mirror planning artifacts into Azure DevOps:

- configure [planning/ado_config.md](./planning/ado_config.md)
- keep planning artifacts under the naming rules in [`.shared/standards/planning-artifact-naming.md`](./.shared/standards/planning-artifact-naming.md)
- validate with `py planning/scripts/ado_update.py validate`

If not, leave `planning/ado_config.md` as an unused optional scaffold artifact or remove it as part of project-specific tailoring.

### 5. Stand Up The Implementation Surface

In the workspace layout this step happens inside each app repo instead: seed from [`.shared/templates/app-repo/`](./.shared/templates/app-repo/), add the stack-specific structure there, and remove this repo's `src/` skeleton.

For the single-repo layout, use the tracked `src/` skeleton as the starting point:

- [src/orchestration/README.md](./src/orchestration/README.md)
- [src/services/README.md](./src/services/README.md)
- [src/contracts/README.md](./src/contracts/README.md)
- [src/core/README.md](./src/core/README.md)
- [src/api/README.md](./src/api/README.md)
- [src/models/README.md](./src/models/README.md)
- [src/tools/README.md](./src/tools/README.md)

Keep `orchestration/` as the main composition layer and remove directories the adopted project does not actually need.

Optional starter scaffolds for common infra helpers live under [`.shared/templates/python/connectors/`](./.shared/templates/python/connectors/) and [`.shared/templates/python/api/`](./.shared/templates/python/api/). Current examples include Azure Key Vault read, ODBC connectivity, and HTTP/API client starters. Copy them into `src/` only when the adopted project truly needs them.

### 6. Verify The Template State

Install the tooling dependencies once (see the Setup section in [README.md](./README.md)), then run:

```powershell
py -B .shared/scripts/repo_health.py
py -B .shared/scripts/doc_sync_check.py
py -B -m pytest
```

Run `py planning/scripts/ado_update.py validate` only if the project uses the ADO mirror workflow.

## Delivery Workflow

Delivery flows through five pipelines, documented in [pipeline-howto.md](./pipeline-howto.md):

- [`.shared/skills/project-implementation/SKILL.md`](./.shared/skills/project-implementation/SKILL.md)
  Turn a project brief into a scoped project repo: council-approved charter and stack, milestones, stories, architecture docs, tracking, and a scaffold PR. This is also how the template gets adopted for a new project.
- [`.shared/skills/feature-implementation/SKILL.md`](./.shared/skills/feature-implementation/SKILL.md)
  Drive one story (or ad-hoc feature) from scope contract through council review, task-sized commits, eval-gated acceptance, docs, and the final PR.
- [`.shared/skills/bugfix-remediation/SKILL.md`](./.shared/skills/bugfix-remediation/SKILL.md)
  Reproduce-first defect fixing with a regression guard (including a hotfix mode for urgent production impact).
- [`.shared/skills/maintenance-remediation/SKILL.md`](./.shared/skills/maintenance-remediation/SKILL.md)
  Behavior-preserving upkeep — dependency upgrades, security patches, deprecations — with a green baseline before changes and regression evidence after.
- [`.shared/skills/release-readiness/SKILL.md`](./.shared/skills/release-readiness/SKILL.md)
  Milestone/release verification: aggregate acceptance evidence, run the eval bench, audit docs and tracking, and prepare draft release artifacts. Humans publish; the pipeline never tags or deploys.

Planning artifacts land under `planning/milestones/` as a nested tree — one folder per milestone, sprint folders within it, story folders within each sprint, and task folders within each story (plus per-story `deliverables/`) — and under `planning/reviews/` (bugfix, maintenance, and release-readiness review groups), named per [`.shared/standards/planning-artifact-naming.md`](./.shared/standards/planning-artifact-naming.md).

The pipelines dispatch the role agents in `.shared/agents/` (implementer, test-engineer, code-reviewer, complexity-reviewer, frontend-verifier, db-verifier, doc-curator, release-scribe, and the council pair). Use [`.shared/skills/adr/SKILL.md`](./.shared/skills/adr/SKILL.md) when a change introduces an architectural decision.

## Git Hosting And ADO

This template can be used with either GitHub-hosted repos or Azure DevOps-backed Git repos because the underlying version control workflow is just Git.

Important distinction:

- Git hosting
  Where the repo lives and where pushes, branches, and PRs happen.
- ADO mirror workflow
  An optional planning integration that mirrors repo planning artifacts into Azure DevOps work items.

What this means in practice:

- Yes, the repo can push to GitHub.
- Yes, the repo can also live in or push to an Azure DevOps Git repo.
- The optional `planning/scripts/ado_update.py` workflow is about Azure DevOps work items, not about where Git pushes go.
- The GitHub PR template in `.github/` is useful when the repo is hosted on GitHub. If the repo is hosted only in Azure DevOps, that file is harmless but ADO will not use it automatically for PR UI.

## GitHub SSH Setup

When the adopted project is hosted on GitHub and contributors want SSH-based Git authentication plus GitHub-verified SSH commit signing, follow the step-by-step workflow in [`.shared/standards/github-ssh-setup.md`](./.shared/standards/github-ssh-setup.md).

## Onboard Onto An Existing Project

Read in this order:

1. [docs/project_brief.md](./docs/project_brief.md)
2. [docs/project_context.md](./docs/project_context.md)
3. [docs/current_architecture.md](./docs/current_architecture.md)
4. [docs/runtime_runbook.md](./docs/runtime_runbook.md)
5. [planning/project_onboarding.md](./planning/project_onboarding.md)
6. the active goal, story, or review artifacts under [`planning/`](./planning/)

Then confirm:

- current scope and non-goals
- active owners and review expectations
- runtime or environment constraints
- whether ADO mirroring is active
- the repo layout in [planning/repos.md](./planning/repos.md) — single repo, or a workspace with app repos to clone into `apps/`
- which `src/` modules (or app repos) currently own orchestration, services, and interfaces

## Provider Adapters

If you want to invoke the workflows through provider-specific wrappers, use:

- [`.agents/README.md`](./.agents/README.md) for Codex/provider-neutral wrappers
- `.claude/` for Claude-facing wrappers

Those wrappers should stay thin and point back to the canonical assets in `.shared/`.
