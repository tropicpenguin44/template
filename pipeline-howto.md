# Pipeline How-To

The three delivery pipelines are the standard way work gets done in repos adopted from this template. Each is a deterministic stage sequence run by the orchestrating session, dispatching role agents per stage. Canonical definitions live in `.shared/skills/`; this document is the operator's guide.

## Invoking

| Pipeline | Claude Code | Codex | Input |
| --- | --- | --- | --- |
| Feature | `/feature-implementation <story path or request>` | `$feature-implementation <input>` (or pick from `/skills`) | A `U*` story file from project planning, or an ad-hoc feature/review request |
| Project | `/project-implementation <brief path>` | `$project-implementation <brief>` (or pick from `/skills`) | A project brief (markdown or prose) |
| Bugfix | `/bugfix-remediation <defect report>` | `$bugfix-remediation <report>` (or pick from `/skills`) | Observed vs expected behavior and how to trigger it |

Both providers discover the same skills from the repo: Claude Code from `.claude/skills/` (surfaced as slash commands), Codex from `.agents/skills/` (Agent Skills standard; surfaced in the skills selector, `$` mentions, and implicit matching). New skills appear after a session restart.

Invocation is approval for the whole run: the pipeline commits, syncs ADO, pushes, and opens the PR at its prescribed stages. You are only stopped at the user gates below.

## User Gates

- **Feature:** Stage 1 — approve the scope contract (the story file). Iterate on the doc until it says what you want, then the rest runs unattended.
- **Project:** Stage 1 — approve the charter and stack. Stage 6 — provide external-system access and credentials.
- **Bugfix:** none; it stops only if it cannot reproduce the defect.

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

## Where Artifacts Land

- Story plans and task specs: `planning/milestones/sprints/user-stories/U*/`
- Outcome/deliverable docs: `U*/deliverables/D*-*.md`
- Bugfix review groups: `planning/reviews/RR-*/`
- Milestones: `planning/milestones/M*-*.md`
- Durable architecture and context: `docs/` (authority map: `docs/document_authority.md`)
- Council personas: `.shared/standards/council-personas.md`
- Templates: `.shared/standards/templates/`

## Dual-Agent Notes

Canonical behavior lives once in `.shared/`; `.claude/` and `.agents/` are thin adapters over the same specs, so Claude Code and Codex run the same pipelines against the same artifacts. If a provider adapter and a shared spec disagree, the shared spec wins — fix the adapter.
