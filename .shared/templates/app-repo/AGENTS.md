# AGENTS.md

This is `<app-repo-name>`, an application repo inside the `<workspace-name>` workspace. Governance, planning, durable docs, skills, and pipelines live in the parent workspace repo (one directory up), not here.

## If You Are An Agent Reading This

- **Work from the workspace root.** Sessions should launch from the parent directory so the workspace `AGENTS.md`, `planning/`, `docs/`, and delivery pipelines apply. If this session started inside this repo, read `../../AGENTS.md` and `../../planning/repos.md` before doing anything non-trivial, and treat them as the operative contract.
- **Planning and docs do not live here.** Stories, tasks, reviews, deliverables, and architecture docs belong in the workspace repo. Do not create planning artifacts or durable docs in this repo.
- **Branch and commit rules still apply per repo:** story branches are `story/U*-{stub}`, one task = one commit, no pushing directly to the default branch, no force-push over published history, no secrets in commits.

## What This Repo Owns

- Application source, tests, and build configuration.
- Its own Git remote, branches, PRs, and CI — including `.github/pull_request_template.md` and any workflows or hooks.
- A `README.md` limited to running and developing this app; everything architectural points back to the workspace `docs/`.
