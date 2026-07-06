# Maintenance Policy

## Purpose

Define the rules `maintenance-remediation` runs on: how fast each maintenance driver must be addressed, how updates are batched, how versions are pinned, and which changes escalate beyond the pathway's autonomy.

## Drivers

Maintenance work is externally driven upkeep — not a defect and not a feature:

- security advisories (CVEs, platform security bulletins) affecting a dependency or runtime
- framework and API deprecations with an announced removal
- dependency version drift against supported/LTS lines
- platform policy changes (runtime EOL, store or host requirements)
- scheduled maintenance windows the project defines

## Severity Response

| Driver | Expected response |
| --- | --- |
| Critical/high security advisory on a reachable path | Start immediately; standalone PR ahead of other work |
| Security advisory, unreachable or low severity | Next maintenance batch; record the reachability judgment |
| Deprecation with an announced removal date | Schedule before the removal date; do not wait for breakage |
| Version drift / scheduled window | Batch on the project's maintenance cadence |

Reachability judgments are recorded in the RR contract so they can be challenged later.

## Batching Rules

- One `RT-*` task per coherent cluster: a dependency plus the code and config its change forces. Unrelated ecosystems do not share a task.
- Lockfile-only refreshes (patch-level, no manifest change) may batch broadly in one task.
- Major-version jumps get their own task, and their own PR when risk warrants it.
- Never mix maintenance commits with feature or bugfix commits; a latent defect discovered mid-upgrade runs as a nested `bugfix-remediation` with its own commit.

## Pinning And Lockfiles

- Manifests express intent using the ecosystem's convention; lockfiles are committed and authoritative for installs.
- Upgrades change manifest and lockfile deliberately, inside the maintenance task — never as a side effect of unrelated work.
- Pins carrying a recorded reason (compatibility ceiling, license, advisory hold) are user-reserved: lifting one requires the user, and an ADR when the pin reflects an architectural constraint.

## Version Jump Rules

- Patch and minor updates proceed within the pathway's autonomy.
- Major versions require an impact review in the RR contract (breaking-change list, migration cost, rollback) before the update loop starts.
- Replacing a dependency or vendor is not maintenance: it is a stack decision that needs the user and an ADR, and usually `feature-implementation` scope.

## Verification Expectations

- Green baseline before any change; a red suite routes to `bugfix-remediation` first.
- Targeted checks per updated cluster, then the full suite against the baseline.
- `frontend-verifier` / `db-verifier` run when the upgrade touches rendering or the data layer.

## Rollback Expectations

Every maintenance PR states its rollback path — normally "revert the PR" — and explicitly flags anything that makes revert unsafe (data migrations, lockstep external config). Irreversible steps must be named in the risk note before merge.

## Escalation

The pathway stops and escalates per its stop conditions when: the change becomes a feature-scale migration, a dependency must be replaced, a user-reserved pin blocks the target version, or behavior preservation cannot be evidenced.
