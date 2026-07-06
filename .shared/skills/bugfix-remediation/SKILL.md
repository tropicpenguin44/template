# Skill: `bugfix-remediation`

## Purpose

Fix one observed defect through a reproduce-first loop: capture the bad behavior as a failing check, apply the smallest correct fix, and iterate until the behavior is gone and stays gone. This is the lightweight sibling of `feature-implementation` for tweaks, bugs, and focused behavior corrections — no council, no story scaffolding by default.

## Inputs

- the defect report: observed behavior, expected behavior, and how to trigger it
- optionally, the story or task the defect belongs to (for ADO linkage)

## Autonomy Contract

Invoking this skill is approval for the full loop including the fix commit. The PR step runs only when the fix is not part of an already-open story branch; standalone fixes end in their own PR.

## Stages

### Stage 1 — Reproduce

1. Turn the report into a concrete reproduction before touching any code:
   - logic defects: dispatch `test-engineer` to write a failing test that captures the bad behavior
   - visual/interaction defects: dispatch `frontend-verifier` to walk the flow and capture the failure as screenshots and console/network evidence
   - data defects: dispatch `db-verifier` to demonstrate the bad data pattern with a read-only query
2. If the behavior cannot be reproduced, stop and report what was tried — do not fix blind.

### Stage 2 — Remediation contract

1. Create a review group `planning/reviews/RR-*-{stub}/` with a summary file and one `RT-*` task per defect (templates: `.shared/standards/templates/review-report-template.md`).
2. Each task records: reproduction evidence, suspected cause, scope boundary, target repo (`planning/repos.md` id; the fix commit, branch, and PR happen there — see `.shared/standards/repo-layout.md`), and acceptance criteria — at minimum "the reproduction from Stage 1 passes" and "no regression in the surrounding suite."
3. If the defect belongs to an existing story, also add a `T*` task spec under that story so the ADO mirror tracks it; the fix commit then references that task key.

### Stage 3 — Fix loop

Repeat until the reproduction passes:

1. Dispatch `implementer` with the task: smallest correct fix, root cause over symptom, no drive-by refactors.
2. Re-run the exact Stage 1 reproduction (same test, same browser steps, same query).
3. On failure, feed the new evidence back to `implementer`. If three cycles fail, re-diagnose from scratch rather than patching the patch; if the defect turns out to be architectural, escalate to `feature-implementation` scope.

### Stage 4 — Verify and review

1. Dispatch `test-engineer` to run the surrounding suite; the regression test from Stage 1 stays in the codebase.
2. Dispatch `code-reviewer` on the diff; `complexity-reviewer` only when the fix grew beyond a focused change. Blocking findings return to Stage 3.

### Stage 5 — Close out

1. Record the outcome in the review group summary: cause, fix location, evidence before/after.
2. Dispatch `release-scribe` to commit (referencing the RT/T key and evidence; `AB#<id>` when linked to a work item), post the ADO commit comment when linked, and update states.
3. Standalone fixes: push a `fix/RT-*-{stub}` branch in the target repo and open the PR with reproduction and after-evidence in the body (workspace layout: the RR artifacts commit in the workspace repo). Fixes on an active story branch: leave the commit for that story's Stage 10.
4. Report: cause, fix, evidence links, and any follow-up risk observed nearby.

## Hotfix Mode

For urgent production-impacting defects, run the same stages with these adjustments:

- Branch from the production tag or release commit instead of the default branch; name it `hotfix/RT-*-{stub}`.
- Stage 1 accepts log, monitoring, or customer evidence as the reproduction when a local repro cannot be built fast enough — record the exact evidence and how recovery will be observed.
- Keep the fix to the minimum that removes the impact; follow-up hardening becomes a routed follow-up task, not part of the hotfix.
- The regression test remains mandatory before close-out.
- Add a short post-incident note to the RR summary: impact, timeline, cause, and the guard added.
- Deploys and rollbacks remain explicit human actions per `.shared/standards/hooks-and-ci-policy.md`.

## Expected Output

The defect no longer reproduces, a regression check guards it, the fix is committed with tracking updated, and a PR exists when the fix stands alone.

## Stop Conditions

Stop after close-out. Stop early and escalate when the behavior cannot be reproduced, the root cause is architectural, or the fix would require expanding into unrelated scope.
