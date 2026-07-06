# App-Repo Starter

Seed files for a nested application repo in the `workspace` layout (see [repo-layout.md](../../standards/repo-layout.md)). One starter serves any app repo — frontend, backend, or otherwise; nothing here is stack-specific. Stack-specific structure (source layout, dependencies, CI) is added by `project-implementation` Stage 3 or by hand after seeding.

## Usage

For each app repo the project needs:

1. Create the repo directory under `apps/<repo-name>/` in the workspace and `git init` it (or clone the empty remote there).
2. Copy every file in this directory except this README into the new repo root, keeping the `.github/` subfolder.
3. Replace the `<workspace-name>` and `<app-repo-name>` placeholders in the copied `AGENTS.md`.
4. Extend the copied `.gitignore` with stack-specific entries.
5. Register the repo in `planning/repos.md` (id, path, remote, default branch).
6. Write the app repo's own `README.md` — what the app is, how to run it locally. Durable architecture and planning stay in the workspace, so keep it operational.

## Contents

- `AGENTS.md` — pointer contract redirecting agents to the workspace; the only governance file an app repo carries.
- `CLAUDE.md` — thin Claude adapter pointing at the app repo's `AGENTS.md`.
- `.gitignore` — stack-neutral baseline.
- `.github/pull_request_template.md` — per-repo copy of the PR template (Git hosts read this per repository; the workspace copy does not apply to app-repo PRs).
