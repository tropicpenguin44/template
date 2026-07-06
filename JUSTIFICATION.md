# Artifact Justification



This document explains why each intentional tracked scaffold artifact exists in `bsg-standard`.

It covers repository files that define workflow, planning, adapters, standards, starter templates, implementation boundaries, and verification behavior; it does not cover transient local files like `.env`, cache folders, or other ignored machine-specific output.



## Root Artifacts

### `README.md`
This is the fastest orientation document for a new adopter deciding whether the scaffold fits their project. It explains the repo's purpose, top-level structure, and minimum startup path without forcing the reader through every deeper standard first.

### `ONBOARDING.md`
This is the philosophy and operating-model document for the scaffold, so it anchors why the repo is organized the way it is. It is necessary because it turns the template from a pile of files into a coherent delivery system with explicit principles.

### `AGENTS.md`
This is the canonical repo-wide contract that keeps all agents aligned on workflow, safety, scope control, verification, and output discipline. It is necessary because the shared rules need one authoritative home rather than being duplicated across wrappers.

### `CLAUDE.md`
This is a deliberately thin provider shim that tells Claude to defer to the shared contract instead of inventing a parallel workflow. It is necessary because provider-specific entrypoints still need a local discovery surface even when the real policy lives elsewhere.

### `.gitignore`
This keeps local secrets, caches, temporary test outputs, and other machine-specific noise out of version control. It is necessary because the scaffold is meant to be reused cleanly across projects and contributors.

### `.gitattributes`
This normalizes line endings for text files so the scaffold behaves identically across Windows and non-Windows contributors. It is necessary because encoding drift (BOMs, mixed CRLF/LF) has already broken the repo's own frontmatter tooling once and is cheap to prevent at the Git layer.

### `.env.template`
This gives adopters a safe example of the configuration shape without shipping real credentials. It is necessary because the ADO tooling and future project automation need discoverable environment conventions.

### `requirements.txt`
This defines the minimal Python dependencies needed to run the scaffold's validation and ADO-planning tooling. It is necessary because the repo includes real executable automation, not just static documentation.

### `pytest.ini`
This centralizes pytest behavior for the scaffold so verification runs consistently and temp output stays in sanctioned locations. It is necessary because the repo wants repeatable checks without polluting the workspace.

### `JUSTIFICATION.md`
This file explains why each intentional scaffold artifact exists, which makes the template easier to prune, adapt, or defend during adoption. It is necessary because a reusable template accumulates structure quickly and benefits from explicit rationale.

### `pipeline-howto.md`
This is the operator's guide to the five delivery pipelines: how to choose between them, how to invoke them, their stage sequences, user gates, the per-role model matrix for Claude Code and Codex, and the ADO wiring. It is necessary because the pipelines are the repo's primary delivery mechanism and need one discoverable entry point.

## GitHub Surface

### `.github/pull_request_template.md`
This gives GitHub-hosted projects a ready-made PR structure that matches the repo's delivery expectations around outcome, verification, docs, and risks. It is necessary because handoff quality is part of the scaffold's operating model, not an afterthought.

## .shared Agent Specs

### `.shared/agents/code-reviewer/SPEC.md`
This is the canonical spec for correctness, regression, and behavior review. It is necessary because every pipeline gates task completion on an independent correctness pass.

### `.shared/agents/complexity-reviewer/SPEC.md`
This is the canonical spec for simplification and unnecessary-complexity review. It is necessary because the scaffold wants complexity challenged explicitly instead of assuming normal review will catch it.

### `.shared/agents/council-reviewer/SPEC.md`
This is the canonical spec for the persona-driven plan reviewer used at pipeline council gates. It is necessary because one parameterized reviewer role plus the personas standard replaces ten near-identical agent files while preserving five distinct review lenses per pipeline.

### `.shared/agents/council-synthesizer/SPEC.md`
This is the canonical spec for merging five persona verdicts into one actionable revision list. It is necessary because raw multi-reviewer output is contradictory by design and the pipelines need a single decision to act on.

### `.shared/agents/db-verifier/SPEC.md`
This is the canonical spec for read-only database verification. It is necessary because data-layer acceptance criteria need query-backed evidence gathered under a strict no-mutation boundary.

### `.shared/agents/doc-curator/SPEC.md`
This is the canonical spec for recording outcomes and keeping docs truthful as implementation progresses. It is necessary because documentation maintenance is a pipeline stage with an owner, not goodwill.

### `.shared/agents/frontend-verifier/SPEC.md`
This is the canonical spec for browser-based visual verification of user-facing behavior. It is necessary because UI acceptance criteria need on-screen evidence, not just passing unit tests.

### `.shared/agents/implementer/SPEC.md`
This is the canonical spec for one-task-one-commit implementation with a smallest-correct-change decision ladder. It is necessary because the pipelines separate writing code from planning and reviewing it, and the minimal-change discipline lives here.

### `.shared/agents/release-scribe/SPEC.md`
This is the canonical spec for commit messages, PR bodies, and ADO work-item updates at delivery points. It is necessary because commit-to-task and PR-to-story traceability is an automated pipeline output, not a manual habit.

### `.shared/agents/test-engineer/SPEC.md`
This is the canonical spec for writing and running the tests and evals that prove acceptance criteria. It is necessary because eval-gated acceptance requires an executable verification role, not just a strategy document.

## .shared Skill Specs

### `.shared/skills/adr/SKILL.md`
This is the canonical workflow for creating or updating an architecture decision record, including the check for whether one is warranted. It is necessary because meaningful design choices need durable rationale that survives beyond a single branch or conversation.

### `.shared/skills/bugfix-remediation/SKILL.md`
This is the canonical reproduce-first defect pipeline: capture the failure as a test, visual walk-through, or data query, fix minimally, and iterate until the behavior is gone with a regression guard. It is necessary because bug fixing has a distinct shape from feature delivery and deserves its own deterministic path.

### `.shared/skills/maintenance-remediation/SKILL.md`
This is the canonical behavior-preserving upkeep pipeline: name the maintenance driver, contract the compatibility boundary, baseline the suite, update incrementally, and prove nothing user-visible changed. It is necessary because dependency upgrades, security patches, and deprecations recur in every repo and fit neither the defect shape of bugfix nor the new-outcome shape of feature delivery.

### `.shared/skills/release-readiness/SKILL.md`
This is the canonical milestone/release verification pipeline: aggregate story acceptance evidence, run the full test and eval bench, audit doc/ADR/tracking coherence, and produce a readiness report with draft release artifacts or a routed remediation list. It is necessary because milestone review gates and the prepare/publish split in the hooks-and-CI policy need a pipeline that assembles release evidence without ever executing the release.

### `.shared/skills/feature-implementation/SKILL.md`
This is the canonical feature delivery pipeline: scope contract, atomic task breakdown, council approval, implemented-and-reviewed commits, eval-gated acceptance, docs, ADO tracking, and the final PR. It is necessary because it is the repo's primary delivery mechanism.

### `.shared/skills/project-implementation/SKILL.md`
This is the canonical project bootstrap pipeline: brief to council-approved charter and stack, scaffolded repo, milestones and stories ready for feature-implementation, architecture docs, eval bench, external systems, tracking, and a scaffold PR. It is necessary because project setup is repeatable work that should produce a consistent, immediately usable repo.

## .shared Scripts

### `.shared/scripts/_repo_checks.py`
This is the common utility layer behind the scaffold health checks. It is necessary because the repo has multiple validation scripts that should share path and finding logic instead of duplicating it.

### `.shared/scripts/doc_sync_check.py`
This validates markdown links and document-authority references across the scaffold. It is necessary because a template that relies on cross-referenced guidance becomes fragile quickly if links drift.

### `.shared/scripts/repo_health.py`
This validates the presence and thinness expectations of key scaffold files and wrappers. It is necessary because the template wants a lightweight automated way to catch structural drift early.

## .shared Standards And Templates

### `.shared/standards/ado-mirror-workflow.md`
This captures the durable policy for the optional Azure DevOps mirror workflow. It is necessary because ADO integration is significant enough to need one shared explanation rather than scattered notes.

### `.shared/standards/adr-policy.md`
This defines how the scaffold expects ADRs to be used and maintained. It is necessary because architecture records only help when the team shares a consistent threshold and format for them.

### `.shared/standards/documentation-hygiene.md`
This defines the durable expectations for keeping documentation trustworthy and current. It is necessary because the repo treats docs as first-class operational artifacts.

### `.shared/standards/github-ssh-setup.md`
This documents the repeatable workflow for SSH-based GitHub authentication and verified SSH commit signing. It is necessary because contributor machine setup is durable shared procedure, not onboarding philosophy, so it lives with the standards instead of inflating `ONBOARDING.md`.

### `.shared/standards/hooks-and-ci-policy.md`
This explains the boundary between advisory local hooks and harder enforcement surfaces like CI or permissions. It is necessary because the scaffold wants safety controls without pretending local hooks are sufficient governance.

### `.shared/standards/maintenance-policy.md`
This defines the rules the maintenance pipeline runs on: severity response per driver, batching, pinning and lockfile discipline, version-jump boundaries, and escalation. It is necessary because behavior-preserving upkeep is only safe to automate when its judgment calls are written down and challengeable.

### `.shared/standards/versioning-and-releases.md`
This defines versioning, tagging, changelog, and release-note conventions, and the prepare/publish boundary between pipelines and humans. It is necessary because release artifacts are only consistent when their format and approval line live in one shared standard.

### `.shared/standards/model-and-context-efficiency.md`
This describes how to choose proportional artifact and model usage when working in the repo. It is necessary because an AI-first scaffold benefits from explicit efficiency norms, not just code norms.

### `.shared/standards/council-personas.md`
This defines the ten persona charters (five per pipeline council) the `council-reviewer` agent runs under, plus the verdict rules. It is necessary because the personas are shared behavior that must stay identical across providers and pipelines.

### `.shared/standards/planning-artifact-naming.md`
This defines the naming conventions for milestones, stories, tasks, deliverables, and reviews. It is necessary because planning artifacts are only reusable and searchable when their structure stays predictable.

### `.shared/standards/templates/adr-template.md`
This gives teams a consistent structure for accepted architecture decisions. It is necessary because template-backed ADRs are easier to review, compare, and maintain over time.

### `.shared/standards/templates/commit-message-template.txt`
This gives delivery work a shared commit-message shape that reflects the repo's planning-oriented workflow. It is necessary because consistent commit framing makes history easier to scan and tie back to scoped work.

### `.shared/standards/templates/deliverable-template.md`
This gives story outcome records a stable shape: what shipped, eval results, what remains open, and follow-ups. It is necessary because pipeline commits and PRs point at deliverable docs as their evidence trail.

### `.shared/standards/templates/milestone-template.md`
This gives milestone planning a small standard shape with exit criteria and review gates. It is necessary because project-implementation produces milestones that other pipelines and humans must read consistently.

### `.shared/standards/templates/project-charter-template.md`
This gives project charters a standard shape covering outcomes, constraints, stack with costs, eval bench, and council results. It is necessary because the charter is the user-approved contract that drives the whole project pipeline.

### `.shared/standards/templates/pr-template.md`
This provides a provider-neutral PR narrative template aligned to the scaffold's handoff expectations. It is necessary because review quality improves when outcomes, verification, and risks are always surfaced.

### `.shared/standards/templates/release-readiness-report-template.md`
This gives release-readiness reports a consistent shape: target, story acceptance, verification, coherence, risks, and a verdict with routed remediation items. It is necessary because the release decision is a human approval that deserves a comparable evidence package every time.

### `.shared/standards/templates/review-report-template.md`
This gives review artifacts a consistent reporting structure. It is necessary because durable reviews are more useful when they can be read and compared quickly.

### `.shared/standards/templates/story-plan-template.md`
This gives story-level planning work a standard shape. It is necessary because the scaffold wants story decomposition to be explicit without re-inventing the format each time.

### `.shared/standards/templates/task-spec-template.md`
This gives task-level execution artifacts a standard shape. It is necessary because small units of work still need clear scope, verification, and handoff cues.

## .shared Starter Templates

### `.shared/templates/python/api/README.md`
This explains how the Python API starter files are intended to be used and, just as importantly, not over-used. It is necessary because optional starters can easily turn into accidental frameworks without explicit boundaries.

### `.shared/templates/python/api/http_client.py`
This provides a thin starter for bounded HTTP integration logic that projects can copy when they need it. It is necessary because many projects need this pattern, but the scaffold does not want to impose a shared runtime package prematurely.

### `.shared/templates/python/api/service_client.py`
This provides a starter showing how endpoint-specific logic can sit above a generic HTTP helper. It is necessary because adopters benefit from an example that preserves the repo's separation between transport details and higher-level behavior.

### `.shared/templates/python/connectors/README.md`
This explains the role and limits of the Python connector starter files. It is necessary because connector examples should accelerate adoption without becoming implicit mandatory architecture.

### `.shared/templates/python/connectors/azure_key_vault_reader.py`
This provides a minimal example for a common secret-read pattern that many enterprise projects need. It is necessary because it shortens setup time while keeping the real implementation project-specific.

### `.shared/templates/python/connectors/odbc_connection.py`
This provides a minimal example for a common database-connection pattern that adopters can tailor. It is necessary because shared starter patterns are useful when they stay small and obviously optional.

## .agents Agent Adapters

### `.agents/agents/*.md`
One thin Codex-facing adapter exists per shared agent spec (`code-reviewer`, `complexity-reviewer`, `council-reviewer`, `council-synthesizer`, `db-verifier`, `doc-curator`, `frontend-verifier`, `implementer`, `release-scribe`, `test-engineer`). Each states when to use the role, points to `AGENTS.md` and the canonical spec, and adds only Codex runtime notes. They are necessary because Codex sessions need a discoverable role surface without duplicating the shared specs.

## .agents Skill Adapters

### `.agents/skills/*/SKILL.md`
One Codex skill exists per shared skill (`adr`, `bugfix-remediation`, `feature-implementation`, `maintenance-remediation`, `project-implementation`, `release-readiness`), in the `<name>/SKILL.md` shape with `name`/`description` frontmatter required by the open Agent Skills standard. Codex discovers `.agents/skills/` at the repo root automatically, making the pipelines invocable from the skills selector and by implicit matching. Each points to `AGENTS.md` and the canonical SKILL.md rather than duplicating the pipeline body.

## .agents Overview

### `.agents/README.md`
This explains why the Codex/provider-neutral adapter layer exists and what it should and should not contain. It is necessary because the repo wants adapters to stay thin instead of silently becoming alternate authorities.

## .claude Agent Adapters

### `.claude/agents/*.md`
One thin Claude subagent definition exists per shared agent spec (same ten roles as `.agents/agents/`). Each carries the runtime frontmatter that matters on Claude Code — `tools` scoped to the role's boundary and `model` per the spec's recommendation — and points to `AGENTS.md` and the canonical spec. They are necessary because per-role model switching and tool boundaries are enforced through this frontmatter.

## .claude Skill Adapters

### `.claude/skills/*/SKILL.md`
One thin Claude skill adapter exists per shared skill, making the pipelines invocable as `/project-implementation`, `/feature-implementation`, `/bugfix-remediation`, `/maintenance-remediation`, `/release-readiness`, and `/adr`. Each points to `AGENTS.md` and the canonical SKILL.md and instructs stage-by-stage execution through the `.claude/agents/` roles. They are necessary because slash-command invocation is the intended user entry point on Claude Code.

## .claude Runtime Files

### `.claude/hooks/README.md`
This reserves a place for Claude-specific hook behavior while keeping the policy intentionally conservative. It is necessary because provider hooks can be useful, but the scaffold does not want them to become the only enforcement layer.

## Docs Surface

### `docs/document_authority.md`
This defines which document owns which class of durable project information. It is necessary because the scaffold wants to prevent competing sources of truth from emerging as a project grows.

### `docs/project_brief.md`
This is the placeholder home for project goals, non-goals, stakeholders, and delivery constraints once the template is adopted. It is necessary because every real project needs a concise business and delivery framing artifact.

### `docs/project_context.md`
This is the placeholder home for domain context, stakeholders, vocabulary, and workflows. It is necessary because contributors and agents need a durable orientation document that is separate from architecture and planning state.

### `docs/current_architecture.md`
This is the placeholder home for the implemented system shape as it actually exists. It is necessary because projects need a durable architecture view that reflects reality rather than intent alone.

### `docs/runtime_runbook.md`
This is the placeholder home for operational startup, validation, and incident-response guidance. It is necessary because runtime knowledge needs a durable operational home rather than being trapped in tribal memory.

### `docs/schemas.md`
This is the placeholder home for durable data contracts the adopted project owns. It is necessary because schemas and interfaces need an authoritative reference when they matter across time or teams.

### `docs/adr/README.md`
This establishes the ADR directory as the durable index for accepted architecture decisions. It is necessary because even an empty ADR surface needs a known convention before the first decision lands.

## Planning Surface

### `planning/project_onboarding.md`
This is the machine-readable onboarding and automation-preference surface for an adopted project. It is necessary because some repo automation and cross-linking needs structured metadata rather than only prose docs.

### `planning/ado_config.md`
This is the optional repo-side contract for mirroring planning artifacts into Azure DevOps work items. It is necessary because ADO sync behavior needs explicit configuration if a team chooses to use it.

### `planning/milestones/README.md`
This explains how milestone, sprint, story, and task planning should be organized in the repo. It is necessary because structured delivery planning only scales when the artifact layout is predictable.

### `planning/milestones/sprints/user-stories/README.md`
This explains the expected folder and file shape for story-sized planning work. It is necessary because story decomposition is one of the scaffold's supported planning modes and needs a discoverable convention.

### `planning/reviews/README.md`
This explains when and how durable review artifacts should live under planning. It is necessary because not every review needs to persist, but the repo wants a clear home for the ones that do.

### `planning/scripts/ado_update.py`
This is the executable backbone of the optional Azure DevOps mirror workflow. It is necessary because the scaffold offers a real planning integration, not just documentation about one.

## Rules Surface

### `rules/README.md`
This explains what `rules/` is for and, just as importantly, what should not be placed there. It is necessary because the scaffold wants scoped overlays without letting them become a second root contract.

### `rules/paths/src.md`
This adds narrow implementation-surface guidance for changes under `src/`. It is necessary because code changes have risks and expectations that are more specific than the repo-wide defaults.

### `rules/paths/tests.md`
This adds narrow guidance for tests, fixtures, and temporary output behavior. It is necessary because verification work has its own hygiene rules that are useful to state separately.

### `rules/providers/claude.md`
This adds Claude-specific adapter guidance without polluting the shared root contract. It is necessary because provider surfaces differ, but the repo wants those differences tightly scoped.

### `rules/providers/codex.md`
This adds Codex-specific adapter guidance without polluting the shared root contract. It is necessary because provider surfaces differ, but the repo wants those differences tightly scoped.

### `rules/stacks/python.md`
This adds Python-specific implementation and testing expectations. It is necessary because the scaffold ships real Python tooling and benefits from a language-scoped overlay.

## Source Surface

### `src/README.md`
This explains the intended implementation layout and the orchestration-first boundary model. It is necessary because adopters need guidance on how to turn the empty code skeleton into a coherent project structure.

### `src/api/README.md`
This establishes `src/api/` as the thin external-interface surface. It is necessary because the scaffold wants transport concerns separated cleanly from orchestration and business logic.

### `src/contracts/README.md`
This establishes `src/contracts/` as the home for stable external or persistence-facing contracts. It is necessary because contract drift is easier to manage when the boundary has a clear home.

### `src/core/README.md`
This establishes `src/core/` as the home for cross-cutting rules and foundational code. It is necessary because shared low-level logic needs a boundary that is distinct from orchestration and services.

### `src/models/README.md`
This establishes `src/models/` as an optional internal modeling surface when a project needs one. It is necessary because the scaffold wants to allow this boundary without forcing it into every project.

### `src/orchestration/README.md`
This establishes `src/orchestration/` as the main composition layer for real workflows. It is necessary because orchestration-first design is one of the scaffold's strongest architectural opinions.

### `src/services/README.md`
This establishes `src/services/` as the home for reusable business services and adapters. It is necessary because the scaffold wants logic reuse without collapsing everything into orchestration or interfaces.

### `src/tools/README.md`
This establishes `src/tools/` as a home for bounded tool wrappers and utility integrations. It is necessary because some helper integrations do not fit neatly into the other implementation layers.

## Test Surface

### `tests/README.md`
This explains how the scaffold expects test code, fixtures, and ephemeral output to be organized. It is necessary because verification is a first-class surface in the repo, not a miscellaneous afterthought.

### `tests/conftest.py`
This centralizes pytest-specific repo behavior that should apply across scaffold tests. It is necessary because the repo wants verification to run cleanly without leaving bytecode noise behind in the workspace.

### `tests/test_scripts/test_ado_update.py`
This exercises the most substantial script in the repo: the ADO planning-sync workflow. It is necessary because executable automation in a scaffold still needs regression protection if the template is going to stay trustworthy.
