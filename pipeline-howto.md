# Pipeline How-To

The five delivery pipelines are the standard way work gets done in repos adopted from this template. Each is a deterministic stage sequence run by the orchestrating session, dispatching role agents per stage. Canonical definitions live in `.shared/skills/`; this document is the operator's guide.

## Invoking

| Pipeline | Claude Code | Codex | Input |
| --- | --- | --- | --- |
| Feature | `/feature-implementation <story path or request>` | `$feature-implementation <input>` (or pick from `/skills`) | A `U*` story file from project planning, or an ad-hoc feature/review request |
| Project | `/project-implementation <brief path>` | `$project-implementation <brief>` (or pick from `/skills`) | A project brief (markdown or prose) |
| Bugfix | `/bugfix-remediation <defect report>` | `$bugfix-remediation <report>` (or pick from `/skills`) | Observed vs expected behavior and how to trigger it |
| Maintenance | `/maintenance-remediation <driver>` | `$maintenance-remediation <driver>` (or pick from `/skills`) | A maintenance driver: advisory, deprecation, dependency batch, or scheduled window |
| Release | `/release-readiness <target>` | `$release-readiness <target>` (or pick from `/skills`) | A milestone (`M*`), story set, or version intent to verify for release |

Both providers discover the same skills from the repo: Claude Code from `.claude/skills/` (surfaced as slash commands), Codex from `.agents/skills/` (Agent Skills standard; surfaced in the skills selector, `$` mentions, and implicit matching). New skills appear after a session restart.

Invocation is approval for the whole run: the pipeline commits, syncs ADO, pushes, and opens the PR at its prescribed stages. You are only stopped at the user gates below.

## User Gates

- **Feature:** Stage 1 — approve the scope contract (the story file). Iterate on the doc until it says what you want, then the rest runs unattended.
- **Project:** Stage 1 — approve the charter and stack. Stage 6 — provide external-system access and credentials.
- **Bugfix:** none; it stops only if it cannot reproduce the defect.
- **Maintenance:** none; it stops only at its escalation boundaries (feature-scale migrations, dependency replacement, user-reserved pins).
- **Release:** the release itself — the pathway prepares the report and draft artifacts; tagging, publishing, and deploying are always yours.

## Choosing A Pathway

| The work is... | Pathway |
| --- | --- |
| A new project from a brief | `/project-implementation` |
| A new outcome or behavior change (story or ad-hoc request) | `/feature-implementation` |
| An observed defect: something behaves wrong | `/bugfix-remediation` |
| Behavior-preserving upkeep: upgrades, advisories, deprecations, drift | `/maintenance-remediation` |
| Verifying a milestone or release candidate is shippable | `/release-readiness` |

Routing rules at the edges:

- A defect discovered during maintenance pauses the upgrade for a nested `/bugfix-remediation` (its own commit), then the upgrade resumes.
- An upgrade that forces a breaking migration escalates from maintenance to `/feature-implementation`; replacing a dependency or vendor is a stack decision that needs the user and an ADR first.
- A bugfix whose root cause is architectural escalates to `/feature-implementation`.
- Urgent production-impacting defects run `/bugfix-remediation` in hotfix mode (branch from the production tag, log/monitoring evidence accepted as the reproduction).
- `/release-readiness` never fixes anything: its remediation list routes each item to `/bugfix-remediation`, `/maintenance-remediation`, or a remediation task under the owning story.
- Architectural decisions inside any pathway invoke the supporting `adr` skill; `adr` is not a delivery pathway.

## What Each Pipeline Does

### `/feature-implementation`

1. **Scope contract** — story file (`U*`) with outcome, scope, acceptance criteria, eval plan. *User gate.*
2. **Task breakdown** — atomic, commit-sized task specs (`T*`).
3. **Council** — five personas (enterprise-architect, security-advisor, performance-engineer, project-sme, project-context) review in parallel; a synthesizer merges objections; the plan revises and re-runs until all five approve (max three rounds, then unresolved items come to you).
4. **Tracking + branch** — ADO work items created/updated; story branch cut; states set.
5. **Task loop** — per task: implement → tests/evals → frontend/DB verification where relevant → code review + complexity review → outcome recorded in the deliverable doc → commit with ADO comment.
6. **Story verification** — full suite plus story-level evals against every acceptance criterion.
7. **Gap remediation** — unmet criteria become remediation tasks and loop back.
8. **Docs close-out** — deliverable finalized, `docs/` updated, ADR check, doc-sync clean.
9. **Final review** — fresh full-diff review.
10. **PR** — pushed, PR opened from the template, ADO PR comment and state transition.

### `/project-implementation`

1. **Charter** — problem, outcomes, constraints, full tech stack with costs. *User gate.*
2. **Council** — five personas (cfo, cto, cracked-engineer, seasoned-vet, operator) pressure-test charter and stack until approved.
3. **Scaffold** — new repo from this template, placeholders filled, `src/` tailored to the stack.
4. **Delivery plan** — milestones (`M*`), stories (`U*`) each ready for `/feature-implementation`, eval bench recommendation.
5. **Architecture** — durable `docs/current_architecture.md` with a Mermaid diagram, foundational ADRs, review gates marked per milestone.
6. **External systems** — DB schemas, integrations, credentials to `.env`/vault, stack documented. *User gate for access.*
7. **Tracking** — ADO config filled, work items created.
8. **Remote** — repo pushed, scaffold PR into main.

### `/bugfix-remediation`

1. **Reproduce first** — failing test, browser walk-through with screenshots, or read-only data query proving the defect. No repro, no fix.
2. **Contract** — `RR-*` review group (plus a `T*` task under the owning story when ADO linkage is wanted).
3. **Fix loop** — smallest correct fix, re-run the exact reproduction, iterate; three failed cycles forces re-diagnosis.
4. **Verify + review** — surrounding suite, regression test kept, code review.
5. **Close out** — commit with evidence, ADO updates, standalone PR when not part of an open story branch.

For urgent production impact, hotfix mode adjusts the same stages: branch from the production tag, accept log/monitoring evidence as the reproduction, minimal fix, mandatory regression test, and a post-incident note in the RR summary.

### `/maintenance-remediation`

1. **Contract** — RR group naming the driver (advisory, deprecation, drift, window), blast radius, target versions, rollback plan, and behavior-preservation criteria.
2. **Baseline** — full suite green before any change; a red baseline routes to `/bugfix-remediation` first.
3. **Update loop** — one dependency cluster per task: smallest change, targeted checks, then the baseline suite; major versions get an impact review first.
4. **Verify + review** — full suite against the baseline, runtime verifiers where rendering or data changed, code review (plus complexity review when churn grew beyond mechanical bumps).
5. **ADR check** — vendor, integration, persistence, or security-boundary changes per the ADR policy.
6. **Close out** — docs/runbook updates, commit and PR with risk and rollback notes on a `maint/RR-*` branch.

Policy: `.shared/standards/maintenance-policy.md`.

### `/release-readiness`

1. **Inventory** — the milestone's stories, criteria, deliverables, PR and ADO state; gaps recorded immediately.
2. **Verification sweep** — full suite plus the milestone eval bench; end-to-end flows via the runtime verifiers.
3. **Coherence audit** — doc sync and repo health, runbook drift, ADR follow-through (missing ADRs block), changelog/release-note drafting, tracking audit.
4. **Verdict** — ready, or a remediation list with each item routed to its pathway.
5. **Release prep** — draft release notes, changelog entry, and version/tag proposal. *User gate: you publish; it never tags, deploys, or merges to a protected branch.*

Report template: `.shared/standards/templates/release-readiness-report-template.md`; conventions: `.shared/standards/versioning-and-releases.md`.

## Model Matrix

Frontier models are spent where judgment compounds (orchestration, synthesis); cheap models take mechanical work.

| Role | Claude Code | Codex |
| --- | --- | --- |
| Orchestrator (your session) | Opus | `gpt-5.5`, effort `high` (`xhigh` for Stage 1 scoping/charter) |
| `council-reviewer` | `sonnet` | `gpt-5.4`, `medium` |
| `council-synthesizer` | `opus` | `gpt-5.5`, `high` |
| `implementer` | `sonnet` | `gpt-5.5`, `medium` |
| `code-reviewer` | `sonnet` | `gpt-5.4`, `high` |
| `complexity-reviewer` | `sonnet` | `gpt-5.4`, `medium` |
| `test-engineer` | `sonnet` | `gpt-5.4`, `medium` |
| `frontend-verifier` | `sonnet` | `gpt-5.4`, `medium` |
| `db-verifier` | `haiku` | `gpt-5.4-mini`, `low` |
| `doc-curator` | `haiku` | `gpt-5.4-mini`, `low` |
| `release-scribe` | `haiku` | `gpt-5.4-mini`, `low` |

**Claude Code** — already wired: each `.claude/agents/*.md` sets `model:` in frontmatter, so subagent dispatch switches models automatically. Run the orchestrating session itself on Opus.

**Codex** — no per-subagent model switching in one session. Two options:

1. *Single-session (default):* run the whole pipeline on `gpt-5.5 medium` and raise effort manually for scoping/synthesis. Simple, costs more.
2. *Profile switching:* define profiles in `~/.codex/config.toml` and run role passes via `codex exec --profile <role>` from the orchestrating session:

```toml
[profiles.frontier]
model = "gpt-5.5"
model_reasoning_effort = "high"

[profiles.worker]
model = "gpt-5.5"
model_reasoning_effort = "medium"

[profiles.reviewer]
model = "gpt-5.4"
model_reasoning_effort = "high"

[profiles.cheap]
model = "gpt-5.4-mini"
model_reasoning_effort = "low"
```

## ADO Wiring

All tracking flows through `planning/scripts/ado_update.py` (config: `planning/ado_config.md`, PAT via `ADO_PAT` in `.env`):

- story/task files carry ADO frontmatter → `validate` then `apply` creates/updates work items with parent links
- each task commit → `comment-commit` posts the SHA and summary to the task's work item; commit messages include `AB#<id>` where the host supports auto-linking
- task/story state changes → `set-state`
- PR opened/merged → `comment-pr` posts the readiness summary with checked acceptance criteria; `pr-transition` maps the PR event to a work-item state

Projects that skip ADO leave `ado_sync: disabled` in frontmatter; pipelines skip the tracking stages cleanly.

## Repo Layouts

Adopted projects declare their layout in `planning/repos.md` (rules: `.shared/standards/repo-layout.md`):

- **`single`** (default): this repo is the application. Pipelines behave exactly as described above.
- **`workspace`**: this repo holds governance, planning, and docs; app repos (one or more — e.g. a frontend and a backend) live under `apps/`, each its own Git repo and remote, gitignored here. Stories name their target repos, each task targets exactly one, and the branch/commit/PR stages run per touched app repo with identically named branches and cross-linked PRs. Planning artifacts, deliverables, and `docs/` always commit in the workspace repo. Push the workspace repo to its own remote to share planning with contributors.

Sessions always launch from this repo's root in either layout; app repos carry pointer contracts seeded from `.shared/templates/app-repo/`.

## Where Artifacts Land

- Milestones, sprints, stories, and tasks nest as folders: `planning/milestones/M*/S*/U*/T*/`, each level holding its own descriptive `.md`
- Story plans and task specs: `planning/milestones/M*/S*/U*/`
- Outcome/deliverable docs: `U*/deliverables/D*-*.md`
- Bugfix, maintenance, and release-readiness review groups: `planning/reviews/RR-*/`
- Changelog: `CHANGELOG.md` (created at the first release; conventions: `.shared/standards/versioning-and-releases.md`)
- Durable architecture and context: `docs/` (authority map: `docs/document_authority.md`)
- Council personas: `.shared/standards/council-personas.md`
- Templates: `.shared/standards/templates/`

In the workspace layout every artifact above stays in the workspace repo; app repos hold only code, tests, and their own per-repo Git furniture (PR template, CI, hooks).

## Dual-Agent Notes

Canonical behavior lives once in `.shared/`; `.claude/` and `.agents/` are thin adapters over the same specs, so Claude Code and Codex run the same pipelines against the same artifacts. If a provider adapter and a shared spec disagree, the shared spec wins — fix the adapter.
