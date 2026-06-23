# Onboarding

Use this file in two situations:

1. adopting the template for a new project
2. onboarding a contributor or agent onto an already adopted project

## Repo Philosophy

This repo is built around a small set of operating principles.

### 1. Goal-Driven Delivery

Work should start from a bounded goal, story, or task rather than from ad hoc coding. Planning artifacts in `planning/` exist so scope, acceptance criteria, verification, and handoff expectations are explicit before implementation begins.

### 2. Dual-Agent Separation Of Duties

The repo expects a separation between execution-oriented work and review-oriented work. Skills such as `goal-execute`, `task-implement`, and `minimal-change` drive implementation, while agents such as `code-reviewer`, `complexity-reviewer`, `doc-hygiene`, and `test-strategist` provide independent critique and readiness checks.

### 3. Minimal, Well-Scoped Changes

Implementation should prefer the smallest safe change that solves the real problem. The repo is intentionally biased against broad rewrites, duplicate paths, compatibility shims, and opportunistic cleanup that expands scope without earning it.

### 4. Canonical Shared Workflows

Reusable process logic should exist once in `.shared/`. Provider-specific surfaces under `.claude/` and `.agents/` are adapters, not alternate sources of truth. This keeps planning, implementation, review, and reporting consistent across tools.

### 5. Clear Boundaries Between Project Knowledge, Planning, And Code

- `docs/` holds durable project knowledge.
- `planning/` holds delivery and review state.
- `src/` holds implementation code.
- `tests/` holds automated verification.

That separation is meant to keep the repo understandable, auditable, and easier for both humans and agents to navigate.

## Core Model

This repo separates work into a few clear surfaces:

- `docs/`
  Durable project knowledge such as project brief, context, architecture, runtime operations, and schemas.
- `planning/`
  Delivery artifacts such as goals, stories, tasks, reviews, and onboarding preferences.
- `src/`
  Implementation code, with `orchestration/` as the main workflow composition layer.
- `.shared/`
  Canonical reusable skills, agent specs, standards, and templates.
- `.claude/` and `.agents/`
  Thin provider adapters that point back to the canonical shared sources.

## Adopt The Template

### 0. Copy The Template Into A New Repo

When adopting this scaffold in Azure DevOps, create a new target repo for the real project and copy this template's contents into it rather than cloning this repo and continuing from its Git history.

The goal is to start the adopted project as its own repository with its own remote, branches, PRs, and audit trail, while still inheriting the scaffold structure and files. In practice, copy the working tree contents, do not carry forward the source repo's `.git` directory, and then make the first commit in the new ADO repo as the project-specific starting point.

### 1. Read The Canonical Surfaces

- [AGENTS.md](./AGENTS.md) for the repo-wide working contract
- [docs/document_authority.md](./docs/document_authority.md) for where durable information belongs
- [src/README.md](./src/README.md) for the implementation layout
- [tests/README.md](./tests/README.md) for test conventions

### 2. Fill In The Project Placeholders

Update these before active delivery starts:

- [docs/project_brief.md](./docs/project_brief.md)
- [docs/project_context.md](./docs/project_context.md)
- [docs/current_architecture.md](./docs/current_architecture.md)
- [docs/runtime_runbook.md](./docs/runtime_runbook.md)
- [docs/schemas.md](./docs/schemas.md) when the project owns durable data contracts
- [planning/project_onboarding.md](./planning/project_onboarding.md)

### 3. Decide Whether ADO Mirroring Is In Scope

If the project will mirror planning artifacts into Azure DevOps:

- configure [planning/ado_config.md](./planning/ado_config.md)
- keep planning artifacts under the naming rules in [`.shared/standards/planning-artifact-naming.md`](./.shared/standards/planning-artifact-naming.md)
- validate with `py planning/scripts/ado_update.py validate`

If not, leave `planning/ado_config.md` as an unused optional scaffold artifact or remove it as part of project-specific tailoring.

### 4. Stand Up The Implementation Surface

Use the tracked `src/` skeleton as the starting point:

- [src/orchestration/README.md](./src/orchestration/README.md)
- [src/services/README.md](./src/services/README.md)
- [src/contracts/README.md](./src/contracts/README.md)
- [src/core/README.md](./src/core/README.md)
- [src/api/README.md](./src/api/README.md)
- [src/models/README.md](./src/models/README.md)
- [src/tools/README.md](./src/tools/README.md)

Keep `orchestration/` as the main composition layer and remove directories the adopted project does not actually need.

Optional starter scaffolds for common infra helpers live under [`.shared/templates/python/connectors/`](./.shared/templates/python/connectors/) and [`.shared/templates/python/api/`](./.shared/templates/python/api/). Current examples include Azure Key Vault read, ODBC connectivity, and HTTP/API client starters. Copy them into `src/` only when the adopted project truly needs them.

### 5. Verify The Template State

Run:

```powershell
py -B .shared/scripts/repo_health.py
py -B .shared/scripts/doc_sync_check.py
```

Run `py planning/scripts/ado_update.py validate` only if the project uses the ADO mirror workflow.

## Delivery Workflow

### Planning In This Repo

Use `planning/` for real project delivery artifacts:

- `planning/goals/`
  Bounded implementation goals that are ready to drive execution.
- `planning/milestones/sprints/user-stories/`
  Story and task planning when the project wants sprint-oriented delivery artifacts.
- `planning/reviews/`
  Durable review outputs when the project needs them.

Recommended planning skills and agents:

- [`.shared/skills/project-onboarding/SKILL.md`](./.shared/skills/project-onboarding/SKILL.md)
  Use when adopting this template for a new project.
- [`.shared/skills/resource-onboarding/SKILL.md`](./.shared/skills/resource-onboarding/SKILL.md)
  Use when onboarding onto an existing project.
- [`.shared/skills/goal-plan/SKILL.md`](./.shared/skills/goal-plan/SKILL.md)
  Use when a request should become a durable goal document before coding.
- [`.shared/skills/story-plan/SKILL.md`](./.shared/skills/story-plan/SKILL.md)
  Use when a story needs ordered tasks, acceptance criteria, and verification planning.
- [`.shared/skills/llm-council/SKILL.md`](./.shared/skills/llm-council/SKILL.md)
  Use when a goal contains a genuine tradeoff and you want five planning lenses plus a synthesis opinion before locking scope.
- [`.shared/agents/planner/SPEC.md`](./.shared/agents/planner/SPEC.md)
  Use for a planning-focused pass that stays read-only and turns requests into scoped, reviewable work.
- [`.shared/skills/update/SKILL.md`](./.shared/skills/update/SKILL.md)
  Use for task, story, sprint, or project-health status updates.
- [`.shared/agents/update-reporter/SPEC.md`](./.shared/agents/update-reporter/SPEC.md)
  Use when you want a dedicated reporting pass.

Default planning pattern:

1. use `goal-plan` for a bounded feature, bugfix, or change request
2. use `story-plan` if the work needs ordered story/task structure
3. use `llm-council` only when a meaningful tradeoff needs pressure-testing before the plan is finalized
4. keep the durable artifact in `planning/`
5. only start implementation once scope and acceptance criteria are explicit

### Implementation In This Repo

Implementation happens against an approved goal or scoped task, with code living under `src/` and tests under `tests/`.

Recommended implementation skills and agents:

- [`.shared/skills/goal-execute/SKILL.md`](./.shared/skills/goal-execute/SKILL.md)
  Use for the full implementation loop from approved goal through verification and reviewer packaging.
- [`.shared/skills/task-implement/SKILL.md`](./.shared/skills/task-implement/SKILL.md)
  Use when executing one scoped task.
- [`.shared/skills/minimal-change/SKILL.md`](./.shared/skills/minimal-change/SKILL.md)
  Use as the default bias toward the smallest safe change.
- [`.shared/skills/doc-sync/SKILL.md`](./.shared/skills/doc-sync/SKILL.md)
  Use when behavior changes imply doc updates.
- [`.shared/skills/adr/SKILL.md`](./.shared/skills/adr/SKILL.md)
  Use when the change introduces or updates an architecture decision.
- [`.shared/skills/architecture-decision-check/SKILL.md`](./.shared/skills/architecture-decision-check/SKILL.md)
  Use to decide whether an ADR is needed.
- [`.shared/agents/test-strategist/SPEC.md`](./.shared/agents/test-strategist/SPEC.md)
  Use when the verification shape is not obvious.
- [`.shared/agents/repo-governor/SPEC.md`](./.shared/agents/repo-governor/SPEC.md)
  Use when a change may affect repo structure or governance expectations.

Default implementation pattern:

1. read the active goal or task artifact
2. implement the smallest safe change under `src/` and `tests/`
3. run the smallest meaningful verification first
4. update docs when behavior, setup, architecture, or workflow expectations changed
5. keep the planning artifact current enough that another contributor can reconstruct the state

### Review, Commits, And PRs

This repo treats review packaging as part of delivery, not as an afterthought.

Recommended review and handoff skills and agents:

- [`.shared/skills/review-ready/SKILL.md`](./.shared/skills/review-ready/SKILL.md)
  Use when implementation is done and you need a readiness decision plus PR-ready summary.
- [`.shared/agents/code-reviewer/SPEC.md`](./.shared/agents/code-reviewer/SPEC.md)
  Use for correctness, regression, and behavior review.
- [`.shared/agents/complexity-reviewer/SPEC.md`](./.shared/agents/complexity-reviewer/SPEC.md)
  Use for simplification and unnecessary-complexity review.
- [`.shared/agents/doc-hygiene/SPEC.md`](./.shared/agents/doc-hygiene/SPEC.md)
  Use when the change may have left doc drift.

Commit and PR templates:

- [`.shared/standards/templates/commit-message-template.txt`](./.shared/standards/templates/commit-message-template.txt)
  Use as the commit message shape.
- [`.github/pull_request_template.md`](./.github/pull_request_template.md)
  Use as the PR body shape.

Default handoff pattern:

1. run `code-reviewer` and `complexity-reviewer` before calling the work done
2. use `review-ready` to package the branch for handoff
3. draft the commit message from the shared commit template
4. draft the PR body from the GitHub PR template
5. record verification, docs updated or skipped, and residual risks clearly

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

Use this workflow when the adopted project is hosted on GitHub and contributors want SSH-based Git authentication plus GitHub-verified SSH commit signing.

### 1. Create An SSH Key Pair

From PowerShell, generate a dedicated GitHub key under the user's `.ssh` folder:

```powershell
ssh-keygen -q -t ed25519 -C "<github-email>" -f $HOME\.ssh\id_ed25519_github -N '""'
```

This creates:

- private key: `$HOME\.ssh\id_ed25519_github`
- public key: `$HOME\.ssh\id_ed25519_github.pub`

### 2. Add The Key To GitHub For Authentication

Open [https://github.com/settings/keys](https://github.com/settings/keys) and add the public key as an SSH authentication key.

If the repo lives in a GitHub organization with SAML SSO enforcement, authorize that SSH key for the organization after adding it.

### 3. Add The Same Key As A Signing Key

On the same GitHub keys page, add the same public key again as an SSH signing key so GitHub can mark signed commits as `Verified`.

If the GitHub UI separates authentication and signing keys, both entries are needed: one for Git transport and one for commit verification.

### 4. Configure SSH On The Local Machine

Create or update `$HOME\.ssh\config` with a GitHub host entry:

```text
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github
    IdentitiesOnly yes
```

This makes Git use the dedicated GitHub SSH key automatically.

### 5. Switch The Repo Remote From HTTPS To SSH

Inside the repo, point `origin` at the SSH remote:

```powershell
git remote set-url origin git@github.com:<owner>/<repo>.git
```

Verify it with:

```powershell
git remote -v
```

The remote should now show `git@github.com:<owner>/<repo>.git` for fetch and push.

### 6. Configure Git For SSH Commit Signing

Enable SSH signing in Git:

```powershell
git config --global gpg.format ssh
git config --global user.signingkey "$HOME/.ssh/id_ed25519_github.pub"
git config --global commit.gpgsign true
```

If the adopted project wants the setting only for one repo, use repo-local `git config` commands instead of `--global`.

### 7. Use A GitHub-Recognized Commit Email

Commit verification requires a committer email that GitHub can associate with the active account.

Before rewriting or creating commits, confirm that the repo is using an email that is verified on that GitHub account:

```powershell
git config user.email
```

If needed, set the repo-local email explicitly:

```powershell
git config user.email "<verified-github-email>"
```

For enterprise-managed accounts, the verified work email or the enterprise-approved commit identity must match what GitHub recognizes for that account.

### 8. Recreate Unsigned Or Misidentified Commits

If earlier commits were created before SSH signing or before the correct GitHub email was configured, rewrite them so GitHub re-evaluates them with the correct signature and identity.

For a feature branch based on `develop`, a common pattern is:

```powershell
git rebase origin/develop --exec "git commit --amend --no-edit --reset-author -S"
```

Then push the rewritten history:

```powershell
git push --force-with-lease origin HEAD:<branch-name>
```

### 9. Verify In GitHub

After pushing, refresh the commit or PR page in GitHub and confirm the commits show `Verified`.

If commits still show `Unverified`, check these first:

- the SSH public key was added as a signing key, not only an authentication key
- the SSH key was authorized for the GitHub organization if SAML SSO is enforced
- the commit email is verified and recognized by the active GitHub account
- the commits were recreated after the signing key and commit email were configured correctly

### 10. Expected Outcome

Once this setup is complete:

- Git push and fetch should use SSH instead of GitHub HTTPS credential prompts
- signed commits should be eligible for GitHub `Verified` status
- future feature branches can reuse the same SSH auth and signing setup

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
- which `src/` modules currently own orchestration, services, and interfaces

## Provider Adapters

If you want to invoke the workflows through provider-specific wrappers, use:

- [`.agents/README.md`](./.agents/README.md) for Codex/provider-neutral wrappers
- `.claude/` for Claude-facing wrappers

Those wrappers should stay thin and point back to the canonical assets in `.shared/`.




