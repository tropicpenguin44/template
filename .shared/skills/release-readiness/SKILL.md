# Skill: `release-readiness`

## Purpose

Verify that a milestone, release candidate, or merge-to-main is actually shippable: aggregate acceptance evidence across the completed stories, run the full test and eval bench, audit documentation / ADR / tracking coherence, and produce a readiness report with either draft release artifacts or a routed remediation list.

This pathway prepares a release; it never publishes one. Tagging, publishing, and deploys stay behind the explicit human approval gate in `.shared/standards/hooks-and-ci-policy.md`. Its unit of work is the milestone or release — story-level verification belongs to `feature-implementation` Stages 6–9 and is not re-run here.

## Inputs

- the release target: a milestone file (`M*`), an explicit set of story IDs, or a version intent for the default branch
- the milestone's review-gate expectations recorded during `project-implementation` Stage 5
- `.shared/standards/versioning-and-releases.md` for version, tag, changelog, and release-note conventions

## Autonomy Contract

Invoking this skill is approval for the verification sweep, the readiness report, and draft artifacts (release notes, changelog entry, version proposal). Executing the release — tag, publish, deploy, merge to a protected branch — is always a user action; this pathway stops at the prepared package.

## Stages

### Stage 1 — Inventory

1. Enumerate the target's stories with their acceptance criteria, deliverable docs, branch/PR state, and ADO work-item states. Workspace layout (`planning/repos.md`): a story's branch/PR state covers every repo it touched — an unmerged sibling PR in any touched repo is an inventory gap, and the release verdict spans all app repos together.
2. Create a review group `planning/reviews/RR-*-{stub}/` whose summary is the readiness report (`.shared/standards/templates/release-readiness-report-template.md`).
3. Record inventory gaps immediately: unmerged story PRs, stories not done, criteria without recorded evidence.

### Stage 2 — Verification sweep

1. Dispatch `test-engineer` to run the full suite and the milestone-level eval bench, recording measured values against targets.
2. Dispatch `frontend-verifier` / `db-verifier` on the milestone's end-to-end flows where UI or data is in scope.

### Stage 3 — Coherence audit

1. Run `py -B .shared/scripts/repo_health.py` and `py -B .shared/scripts/doc_sync_check.py`; dispatch `doc-curator` to fix findings and sweep `docs/` and the runbook for drift against shipped behavior.
2. ADR follow-through: every change in the release that matches a `.shared/standards/adr-policy.md` trigger has an ADR or a recorded reason. A missing ADR is a blocking finding.
3. Dispatch `doc-curator` to draft the changelog entry and collect release-note material from the stories' deliverable docs per the versioning standard.
4. Tracking audit: ADO story/task states match reality; PRs are linked and in the expected state.

### Stage 4 — Verdict

1. Evaluate every readiness item in the report: story acceptance, verification, coherence, known risks.
2. **Ready:** all criteria evidenced, blocking checks green, docs and tracking coherent — proceed to Stage 5.
3. **Not ready:** write the remediation list — each item routed to its pathway (`bugfix-remediation` for defects, `maintenance-remediation` for dependency/compatibility work, a remediation task under the owning story for unmet criteria) with severity — and stop with the report.

### Stage 5 — Release prep

1. Dispatch `release-scribe` to draft the release notes, the changelog entry, and the version/tag proposal per `.shared/standards/versioning-and-releases.md` (workspace layout: one version/tag proposal per app repo being released; the changelog stays in the workspace repo).
2. Finalize the readiness report with links to all evidence and the prepared artifacts.
3. Report to the user: verdict, evidence summary, prepared artifacts, and the exact release actions awaiting their approval. Do not execute them.

## Expected Output

A completed readiness report with pass/fail per readiness item and evidence links, plus either draft release notes, changelog entry, and version proposal (ready) or a routed remediation list (not ready). No tags, releases, or deploys.

## Stop Conditions

Stop after the report and prepared artifacts — never tag, publish, deploy, or merge to a protected branch. Stop early and escalate when: the eval bench or a required environment is unavailable, the milestone's story inventory is ambiguous, or the gaps exceed remediation (a milestone that is structurally unfinished goes back to planning, not to a remediation list).
