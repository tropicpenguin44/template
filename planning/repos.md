# Repo Manifest

Declares this project's repository layout for the delivery pipelines. Rules and rationale: `.shared/standards/repo-layout.md`. Pipelines resolve every `target_repo` / `target_repos` id in stories and tasks against the table below and stop on ids not listed here.

## Layout

- `layout: single`
- `workspace_flow: direct`

`layout` is `single` (this repo is the application; the default) or `workspace` (this repo holds governance, planning, and docs; app repos live under `apps/`, each its own Git repo). `workspace_flow` applies only to the workspace layout: `direct` commits planning artifacts straight to this repo's default branch; `branch-pr` routes them through a story branch and PR for collaborative review.

## Repos

| id | path | remote | default branch | notes |
| --- | --- | --- | --- | --- |
| `workspace` | `.` | | `main` | this repo — governance, planning, docs (and code, in the single layout) |

In the `workspace` layout, add one row per app repo, for example:

| id | path | remote | default branch | notes |
| --- | --- | --- | --- | --- |
| `web` | `apps/myproject-web` | `git@github.com:org/myproject-web.git` | `main` | frontend |
| `api` | `apps/myproject-api` | `git@github.com:org/myproject-api.git` | `main` | backend |

The id `workspace` is reserved for this repo. In the single layout it is the only row and the default target for all stories and tasks.
