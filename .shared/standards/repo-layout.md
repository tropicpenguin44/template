# Repo Layout

## Purpose

Define the two repository layouts an adopted project can use, and the rules that keep planning, branching, commits, and PRs unambiguous in each. Every pipeline resolves repo targets through the manifest in `planning/repos.md`; nothing infers layout from directory shape.

## The Two Layouts

### `single` (default)

The adopted repo is both the governance surface and the application: code in `src/`, tests in `tests/`, planning in `planning/`, docs in `docs/`. Everything the pipelines do — branch, commit, push, PR — happens in this one repo. This is the template's out-of-the-box behavior and needs no further configuration.

### `workspace`

The adopted repo is a thin **workspace repo** that owns governance (`AGENTS.md`, `.shared/`, adapters), planning (`planning/`), and durable docs (`docs/`) — but not application code. One or more **app repos** live nested inside it under `apps/`, each its own Git repository with its own remote, branches, PRs, and CI:

```
<workspace>/                  <- adopted from bsg-standard; its own Git repo
  AGENTS.md, CLAUDE.md, .shared/, .claude/, .agents/, rules/
  docs/            durable knowledge for the whole project
  planning/        stories, tasks, reviews, repos.md manifest
  apps/            gitignored by the workspace repo
    <app-a>/       independent Git repo (e.g. web frontend)
    <app-b>/       independent Git repo (e.g. api backend)
```

The workspace layout is valid with any number of app repos (one is fine): use it whenever application code must live in its own repo(s) while planning and governance stay unified. The classic case is a frontend repo plus a backend repo; a single app repo whose planning should be tracked and shared separately from the code also qualifies.

Agent sessions launch from the workspace root so the workspace contract, skills, and pipelines govern all work. Each app repo carries a short pointer `AGENTS.md`/`CLAUDE.md` (from `.shared/templates/app-repo/`) so a session accidentally started inside an app repo redirects instead of running contract-free.

## The Repo Manifest

`planning/repos.md` declares the layout and enumerates the repos. Reserved id `workspace` always means the adopted repo itself. In the `workspace` layout, add one row per app repo; pipelines resolve every repo id used in stories and tasks against this table and stop on an unknown id.

## Branch, Commit, And PR Mapping

In the `single` layout the standard rule applies unchanged: one story = one branch = one PR; one task = one commit.

In the `workspace` layout the same rule applies **per repo**:

- Every story names its target repos (`target_repos` frontmatter); every task names exactly one (`target_repo`).
- One story = one branch **per touched app repo**, all named identically (`story/U*-{stub}`), = one PR per touched app repo. Sibling PRs from the same story cross-link each other in their bodies.
- One task = one commit **in its target repo**.
- Planning artifacts, deliverable docs, and `docs/` updates always commit in the **workspace repo**, referencing the story/task key in the commit message. They never live in an app repo.
- By default the workspace repo's planning commits land directly on its default branch (planning is append-heavy and low-conflict). Collaborative teams that want reviewed planning set `workspace_flow: branch-pr` in the manifest, and planning changes then ride a `story/U*-{stub}` branch and PR in the workspace repo like any other change.

## Sharing Planning With Contributors

The workspace repo is a normal Git repo: give it its own remote and push it, and planning, docs, and governance are shared, versioned, and reviewable like any code. Contributors clone the workspace, then clone each app repo listed in the manifest into `apps/` (paths and remotes are all in `planning/repos.md`). In the `single` layout planning ships inside the app repo and is shared automatically.

## Per-Repo Furniture

Git hosts read PR templates, CI workflows, and hooks per repository. Each app repo therefore owns its own `.github/` (or ADO equivalent), seeded from `.shared/templates/app-repo/`. The workspace copy of the PR template governs only workspace PRs.

## Git Mechanics

- The workspace `.gitignore` ignores `apps/`, so nested app repos are never tracked as gitlinks or accidentally committed. Submodules are deliberately not used: planning docs record branches and PR links, which is the traceability that matters, without submodule pointer churn.
- Commands that operate on an app repo run from that repo's root (`apps/<name>/`); resolve the path through the manifest first rather than assuming the current directory.
- An app repo placed outside `apps/` must be listed with its actual path in the manifest and added to the workspace `.gitignore` explicitly. Prefer `apps/`.

## Migrating Single To Workspace

1. Create the app repo(s): move `src/` (and app-specific tests) into `apps/<name>/`, `git init` there, seed the pointer files and `.github/` from `.shared/templates/app-repo/`, and connect a remote.
2. Update `planning/repos.md` to `layout: workspace` with one row per app repo.
3. Remove the now-empty `src/` skeleton from the workspace repo; `planning/`, `docs/`, and governance stay where they are — no planning history is lost.
