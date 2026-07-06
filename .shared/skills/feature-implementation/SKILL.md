# Skill: `feature-implementation`

## Purpose

Drive one scoped feature from initial prompt to merged-ready PR through a fixed stage sequence: scope contract, atomic task breakdown, council approval, implemented-and-reviewed commits, eval-gated acceptance, maintained documentation, ADO tracking, and a final PR.

The orchestrating session runs the stages in order and dispatches the role agents. Stages are not optional and do not reorder; a stage that cannot complete stops the pipeline with a report instead of improvising around the gap.

## Inputs

One of:

- a story produced by `project-implementation` (path to a `U*` story file or its stub)
- an ad-hoc feature, review, or improvement request in prose

Plus repo context: `AGENTS.md`, `docs/`, `planning/`, `.shared/standards/planning-artifact-naming.md` for IDs and paths, and `planning/repos.md` for the repo layout.

## Repo Layout Resolution

All stages resolve repos through `planning/repos.md` (rules: `.shared/standards/repo-layout.md`). In the `single` layout every step below happens in this repo, exactly as written. In the `workspace` layout: story branches, code commits, pushes, and PRs happen in each task's target app repo (identically named branches, one PR per touched repo, cross-linked); planning artifacts, deliverable docs, and `docs/` updates always commit in the workspace repo per its `workspace_flow`. A `target_repo` id not present in the manifest stops the pipeline.

## Autonomy Contract

Invoking this skill is approval to run the whole pipeline. There is exactly one user gate: Stage 1 scope approval. After the user approves the scope contract, the pipeline proceeds through commits, ADO updates, push, and PR creation without further approval prompts. Escalate mid-run only for destructive operations outside the plan, credential gaps, or a council/AC failure that survives the built-in remediation loops.

## Stages

### Stage 1 — Scope contract

1. Read the input and the smallest useful repo context (project brief, architecture, touched code areas).
2. Create or update the story file `planning/milestones/M*/S*/U*/U*-{stub}.md` (nested per `.shared/standards/planning-artifact-naming.md`; create the milestone and sprint folders first for ad-hoc requests that have no planned home) from `.shared/standards/templates/story-plan-template.md`: outcome, non-goals, in/out of scope, target repos (`target_repos` frontmatter), touched areas, acceptance criteria, eval plan, verification plan, ADO frontmatter.
3. Acceptance criteria must be outcome-shaped and checkable: behavior criteria, eval criteria (benchmarks, measurable targets, or concrete deliverable paths), and the standing review gates (`code-reviewer`, `complexity-reviewer` findings resolved).
4. **User gate:** present the story file and iterate until the user approves the scope. Do not proceed on silence.

### Stage 2 — Task breakdown

1. Break the story into atomic tasks, each the size of one reviewable commit, ordered by dependency.
2. Write one task spec per task in its own task folder under the story (`U*/T*-{stub}/T*-{stub}.md` from `.shared/standards/templates/task-spec-template.md`) with goal, scope, target repo, acceptance criteria, implementation notes naming the existing code paths to extend, and the smallest meaningful verification. A task never spans repos; work that touches both sides of a contract (e.g. an API change and its consumer) is adjacent tasks ordered provider-first.
3. Record the task table in the story file.

### Stage 3 — Council review

1. Dispatch five `council-reviewer` agents in parallel — one per feature persona in `.shared/standards/council-personas.md` (enterprise-architect, security-advisor, performance-engineer, project-sme, project-context) — against the story file and task specs.
2. Dispatch `council-synthesizer` with the five replies.
3. If the council verdict is `revise`: apply the synthesis revision list to the story and task specs, then rerun the round.
4. Loop until all five approve, up to three rounds. Objections still open after round three go to the user as an explicit decision list.
5. Record the final synthesis in the story file's `Council Review` section (durable summary only, no transcripts).

### Stage 4 — Tracking and branch

1. If the project uses the ADO mirror: run `py planning/scripts/ado_update.py validate`, fix findings, then `apply` to create/update the story and task work items.
2. Create the story branch (`story/U*-{stub}`) from the default branch of each target repo.
3. Set the story state to in progress (`ado_update.py set-state`).

### Stage 5 — Task loop

For each task, in order:

1. **Implement** — dispatch `implementer` with the task spec, working in the task's target repo. One task, one commit-sized change.
2. **Test** — dispatch `test-engineer` to add/extend tests and run the task's verification plan, including the eval commands named in the criteria.
3. **Runtime verification** — when the task touches UI, dispatch `frontend-verifier`; when it touches the database, dispatch `db-verifier`. Failures return to step 1 with the evidence.
4. **Review** — dispatch `code-reviewer` (correctness) and `complexity-reviewer` (over-engineering) on the working diff. Blocking findings return to step 1; intentionally accepted findings are recorded in the task spec.
5. **Record outcome** — dispatch `doc-curator` to update the story's deliverable doc (`U*/deliverables/D*-{stub}.md` from `.shared/standards/templates/deliverable-template.md`): completed, still open, artifact locations, eval results.
6. **Commit** — dispatch `release-scribe` to write the commit message (task key, deliverable pointer, verification evidence, `AB#<id>` when applicable), commit in the task's target repo (workspace layout: planning/deliverable updates commit separately in the workspace repo), post the ADO commit comment, and update task state.

A task is done only when its acceptance criteria have evidence and both review gates are clear.

### Stage 6 — Story verification

1. Run the full test suite and the story-level eval plan.
2. Re-run `frontend-verifier` / `db-verifier` on the story's end-to-end flows where in scope.
3. Evaluate every story acceptance criterion against evidence; record pass/fail in the story file.

### Stage 7 — Gap remediation

For each unmet criterion: create a remediation task spec, append it to the task table, and run it through Stage 5. Repeat Stage 6 until all criteria pass or a criterion is genuinely blocked — blocked criteria go to the user, never silently waived.

### Stage 8 — Documentation close-out

1. Dispatch `doc-curator` to finalize the deliverable doc (all task outcomes consolidated), update `docs/` where behavior or architecture changed, and clean stale planning notes.
2. Run the `adr` skill's decision check; write an ADR if the story introduced an architectural decision.
3. Run `py -B .shared/scripts/doc_sync_check.py` and fix findings.

### Stage 9 — Final review

Dispatch `code-reviewer` fresh against the full branch diff with the story file, checking: all criteria evidenced, docs updated, commits task-shaped, no leftover scaffolding. Blocking findings loop back to Stage 5 as remediation tasks.

### Stage 10 — Pull request

1. Push the story branch of each touched repo to its remote.
2. Dispatch `release-scribe` to draft each PR body from that repo's `.github/pull_request_template.md` (outcome, implementation, verification evidence, checked acceptance criteria, story link), open the PR against the collaboration branch, post the ADO PR comment (`comment-pr`), and run `pr-transition --event opened`. Workspace layout: sibling PRs from the same story cross-link each other; planning commits land per `workspace_flow`.
3. Report: PR URL(s), work item URLs, deliverable doc path, eval results, and anything intentionally deferred.

## Expected Output

A pushed story branch with one commit per task (per touched repo in the workspace layout), a PR per touched repo whose body evidences the acceptance criteria, synced ADO work items with commit/PR comments, a finalized deliverable doc, and durable docs that match the new behavior.

## Stop Conditions

Stop after Stage 10's report. Stop early and escalate when: the user rejects the scope, council objections survive three rounds, an acceptance criterion is blocked by missing access or credentials, or implementation would cross the approved scope boundary.
