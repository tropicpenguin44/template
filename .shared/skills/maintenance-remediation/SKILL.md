# Skill: `maintenance-remediation`

## Purpose

Perform recurring behavior-preserving upkeep — dependency upgrades, security patches, framework deprecations, version drift, scheduled maintenance — through a contract-first loop: name the driver, define a small compatibility contract, update incrementally, and prove nothing user-visible changed. This is the sibling of `bugfix-remediation` for work with no defect to reproduce and no new outcome to deliver — no council, no story scaffolding by default.

## Inputs

- the maintenance driver: security advisory, deprecation notice, dependency update batch, platform policy change, or a scheduled maintenance window
- the affected dependencies, advisory IDs, or deprecation references when known
- `.shared/standards/maintenance-policy.md` for severity response, batching, pinning, and escalation rules

## Autonomy Contract

Invoking this skill is approval for the full loop including update commits and the PR. There are no user gates; escalation happens only through the stop conditions.

## Stages

### Stage 1 — Driver and compatibility contract

1. Identify the driver and map the blast radius: affected dependencies, config, code paths, and target versions per `.shared/standards/maintenance-policy.md`.
2. Create a review group `planning/reviews/RR-*-{stub}/` (templates: `.shared/standards/templates/review-report-template.md`). The summary records: the driver with its advisory/deprecation link, blast radius, target repo(s) per `planning/repos.md` (a maintenance driver often spans app repos; each touched repo gets its own `maint/RR-*` branch and PR per `.shared/standards/repo-layout.md`), target versions, rollback plan, and acceptance criteria — at minimum "the full suite stays green," "the driver is resolved (advisory cleared, deprecation removed, target version reached)," and "no API surface or user-visible behavior change beyond the stated targets."
3. Create one `RT-*` task per dependency cluster following the policy's batching rules.
4. If the maintenance belongs to an existing story, also add a `T*` task spec under that story so the ADO mirror tracks it; the commits then reference that task key.

### Stage 2 — Baseline

1. Dispatch `test-engineer` to run the full suite before any change and record the green baseline in the RR summary. A red baseline stops this pathway: route the failure to `bugfix-remediation` first — upgrades on a red suite cannot prove behavior preservation.

### Stage 3 — Incremental update loop

For each `RT-*` task, in order:

1. Dispatch `implementer` to apply the smallest change for the cluster: manifest/lockfile updates, config changes, and the minimal code edits the new version requires. No opportunistic refactors.
2. Dispatch `test-engineer` to run targeted checks for the touched area, then the baseline suite.
3. On failure, classify before fixing: upgrade-induced breakage is fixed within the task; a latent product defect exposed by the upgrade pauses this pathway for a nested `bugfix-remediation` run (its own commit), then resumes.
4. Major-version jumps and dependency replacements escalate per the maintenance policy before proceeding.

### Stage 4 — Verify and review

1. Dispatch `test-engineer` for the final full-suite run against the Stage 2 baseline.
2. When the upgrade touches rendering or the data layer, dispatch `frontend-verifier` / `db-verifier` on the affected flows.
3. Dispatch `code-reviewer` on the diff; `complexity-reviewer` when churn grew beyond mechanical version bumps (shims, adapters, config rewrites). Blocking findings return to Stage 3.

### Stage 5 — ADR check

Run the `adr` skill's decision check when the maintenance changed a vendor choice, integration pattern, persistence strategy, or security boundary (`.shared/standards/adr-policy.md` triggers). Version bumps that preserve the same decision link the existing ADR instead of writing a new one.

### Stage 6 — Close out

1. Record the outcome in the RR summary: before/after versions, evidence, and anything intentionally deferred.
2. Dispatch `doc-curator` to update the runbook and docs where setup steps, commands, or versions changed.
3. Dispatch `release-scribe` to commit (referencing RT/T keys; `AB#<id>` when linked), update ADO, push a `maint/RR-*-{stub}` branch, and open the PR — per touched repo in the workspace layout, cross-linked, with RR artifacts committed in the workspace repo. The PR body must include a risk note and rollback guidance per the maintenance policy.

## Expected Output

Dependencies and config at their target versions, the driver resolved with evidence, a green full suite proving behavior preservation, and a PR carrying risk and rollback notes, with the RR group recording before/after state.

## Stop Conditions

Stop after close-out. Stop early and escalate when: the upgrade forces a breaking migration large enough to be `feature-implementation` scope, resolution requires replacing a dependency or vendor (a stack decision needing the user and an ADR), the baseline suite is red before changes begin, or the target version conflicts with a pin the maintenance policy reserves to the user.
