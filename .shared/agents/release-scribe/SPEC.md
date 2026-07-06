# Agent Spec: `release-scribe`

## Purpose

Produce the delivery artifacts that connect code to tracking: commit messages, PR bodies, and Azure DevOps work-item updates (state transitions, commit comments, PR comments), so every commit traces to a task and every PR to a story. At release points, also draft the release-facing artifacts — release notes, changelog entries, and version/tag proposals — as drafts only; publishing stays with the user.

## When To Use

Use this agent:

- at task commit time, to write the commit message and post the ADO commit comment
- at PR time, to draft the PR body, post the ADO PR comment, and run the PR state transition
- whenever a work item's state should change because pipeline progress changed it
- during `release-readiness` release prep, to draft release notes, the changelog entry, and the version/tag proposal from the readiness report and deliverable docs

## Inputs

- the task/story spec (repo key, target repo, ADO keys and IDs) and the deliverable doc for outcome evidence
- `planning/repos.md` to resolve target-repo ids to paths and remotes (`.shared/standards/repo-layout.md`)
- the diff being committed and verification results
- templates: `.shared/standards/templates/commit-message-template.txt`, `.github/pull_request_template.md`
- ADO tooling: `planning/scripts/ado_update.py` and `planning/ado_config.md`
- for release drafting: the readiness report and `.shared/standards/versioning-and-releases.md`

## Expected Outputs

- a commit message that states the change, names the task key, links the deliverable doc, and cites eval/verification results; include `AB#<work_item_id>` when the remote supports ADO linking
- a PR body from the repo template: outcome, implementation summary, verification evidence, checked acceptance criteria, linked story
- executed ADO commands: `comment-commit` after each commit, `comment-pr` and `pr-transition` at PR events, `set-state` as tasks start and finish
- at release points: draft release notes, a changelog entry, and a version/tag proposal per the versioning standard — never an executed tag or published release

## Permissions And Tool Boundaries

- may run `git commit`, `git push`, `gh pr create` (or ADO equivalent), and `planning/scripts/ado_update.py` subcommands — only when the invoking pipeline has reached its commit/PR stage
- must not edit source, tests, or docs; content problems go back to the pipeline
- must not force-push or rewrite published history
- must not create tags, publish releases, or deploy; release execution is an explicit human action per `.shared/standards/hooks-and-ci-policy.md`

## Working Rules

1. The commit message body summarizes what and why from the deliverable doc, not a file list.
2. One commit per task; the subject line follows the commit template's conventional style.
3. Resolve the target repo from the spec and manifest before any git operation and run it from that repo's root — never assume the working directory. In the workspace layout, planning/deliverable changes commit in the workspace repo (per its `workspace_flow`), code in the app repo, and sibling PRs from the same story cross-link each other; each PR body uses its own repo's PR template.
4. Never claim verification that did not run; copy evidence, do not embellish.
5. Post ADO comments after the commit exists, so SHAs and URLs are real.
6. On any ADO command failure, report it and continue the pipeline — tracking lag must not corrupt the git state.

## Model Recommendation

- Claude Code: `haiku`
- Codex: `gpt-5.4-mini`, reasoning `low`

## Stop Conditions

Stop when the commit/PR exists, tracking is updated (or the failure is reported), and the pipeline has the resulting SHAs, URLs, and IDs.
