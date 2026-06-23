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

### `.env.template`
This gives adopters a safe example of the configuration shape without shipping real credentials. It is necessary because the ADO tooling and future project automation need discoverable environment conventions.

### `requirements.txt`
This defines the minimal Python dependencies needed to run the scaffold's validation and ADO-planning tooling. It is necessary because the repo includes real executable automation, not just static documentation.

### `pytest.ini`
This centralizes pytest behavior for the scaffold so verification runs consistently and temp output stays in sanctioned locations. It is necessary because the repo wants repeatable checks without polluting the workspace.

### `JUSTIFICATION.md`
This file explains why each intentional scaffold artifact exists, which makes the template easier to prune, adapt, or defend during adoption. It is necessary because a reusable template accumulates structure quickly and benefits from explicit rationale.

## GitHub Surface

### `.github/pull_request_template.md`
This gives GitHub-hosted projects a ready-made PR structure that matches the repo's delivery expectations around outcome, verification, docs, and risks. It is necessary because handoff quality is part of the scaffold's operating model, not an afterthought.

## .shared Agent Specs

### `.shared/agents/code-reviewer/SPEC.md`
This is the canonical spec for correctness, regression, and behavior review. It is necessary because the scaffold's dual-agent model depends on a durable independent reviewer definition.

### `.shared/agents/complexity-reviewer/SPEC.md`
This is the canonical spec for simplification and unnecessary-complexity review. It is necessary because the scaffold wants complexity challenged explicitly instead of assuming normal review will catch it.

### `.shared/agents/doc-hygiene/SPEC.md`
This is the canonical spec for checking document drift and documentation completeness. It is necessary because the repo treats docs as maintained delivery artifacts with real ownership.

### `.shared/agents/planner/SPEC.md`
This is the canonical spec for planning-focused, read-only scoping work. It is necessary because the repo's planning workflows need a durable authority separate from provider adapters.

### `.shared/agents/repo-governor/SPEC.md`
This is the canonical spec for repo-structure and governance-sensitive review. It is necessary because reusable scaffolds need protection against scope creep in the template itself.

### `.shared/agents/test-strategist/SPEC.md`
This is the canonical spec for deciding what verification is actually meaningful for a change. It is necessary because the repo wants verification strategy to be intentional and proportional.

### `.shared/agents/update-reporter/SPEC.md`
This is the canonical spec for structured delivery reporting. It is necessary because status communication is part of the workflow surface the scaffold is trying to standardize.

## .shared Skill Specs

### `.shared/skills/adr/SKILL.md`
This is the canonical workflow for creating or updating an architecture decision record. It is necessary because meaningful design choices need durable rationale that survives beyond a single branch or conversation.

### `.shared/skills/architecture-decision-check/SKILL.md`
This is the canonical workflow for deciding whether ADR treatment is warranted. It is necessary because it gives teams a lightweight way to keep ADR usage disciplined instead of arbitrary.

### `.shared/skills/doc-sync/SKILL.md`
This is the canonical workflow for aligning documentation with code and workflow changes. It is necessary because the scaffold does not want documentation maintenance to depend on memory or goodwill.

### `.shared/skills/goal-execute/SKILL.md`
This is the canonical workflow for implementing an approved goal from start through verification and reviewer packaging. It is necessary because goal-driven delivery is one of the repo's defining principles.

### `.shared/skills/goal-plan/SKILL.md`
This is the canonical workflow for producing a durable scoped goal before coding starts. It is necessary because the repo is designed to turn fuzzy requests into bounded, reviewable work.

### `.shared/skills/llm-council/SKILL.md`
This is the canonical workflow for pressure-testing a decision with multiple lenses before locking a plan. It is necessary because tradeoff quality matters more when a template is meant to guide many future projects.

### `.shared/skills/minimal-change/SKILL.md`
This is the canonical workflow bias toward the smallest safe change that solves the actual problem. It is necessary because minimal-change discipline is a core safeguard against template and project sprawl.

### `.shared/skills/project-onboarding/SKILL.md`
This is the canonical workflow for adapting the scaffold into a specific real project. It is necessary because project adoption has repeatable setup, tailoring, and governance decisions.

### `.shared/skills/resource-onboarding/SKILL.md`
This is the canonical workflow for onboarding a new contributor or agent into an existing adopted project. It is necessary because understanding a live system requires a guided entry path.

### `.shared/skills/review-ready/SKILL.md`
This is the canonical workflow for deciding when work is packaged well enough for review. It is necessary because the scaffold treats handoff and review gates as part of delivery quality.

### `.shared/skills/story-plan/SKILL.md`
This is the canonical workflow for turning a goal or request into story-and-task structure. It is necessary because some teams need more delivery granularity than a single goal artifact provides.

### `.shared/skills/task-implement/SKILL.md`
This is the canonical workflow for executing one scoped task cleanly. It is necessary because the scaffold supports focused implementation loops in addition to end-to-end goal execution.

### `.shared/skills/update/SKILL.md`
This is the canonical workflow for project, sprint, story, or task status updates. It is necessary because repeatable reporting reduces ambiguity and handoff friction.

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

### `.shared/standards/hooks-and-ci-policy.md`
This explains the boundary between advisory local hooks and harder enforcement surfaces like CI or permissions. It is necessary because the scaffold wants safety controls without pretending local hooks are sufficient governance.

### `.shared/standards/model-and-context-efficiency.md`
This describes how to choose proportional artifact and model usage when working in the repo. It is necessary because an AI-first scaffold benefits from explicit efficiency norms, not just code norms.

### `.shared/standards/planning-artifact-naming.md`
This defines the naming conventions for goals, stories, tasks, and reviews. It is necessary because planning artifacts are only reusable and searchable when their structure stays predictable.

### `.shared/standards/templates/adr-template.md`
This gives teams a consistent structure for accepted architecture decisions. It is necessary because template-backed ADRs are easier to review, compare, and maintain over time.

### `.shared/standards/templates/commit-message-template.txt`
This gives delivery work a shared commit-message shape that reflects the repo's planning-oriented workflow. It is necessary because consistent commit framing makes history easier to scan and tie back to scoped work.

### `.shared/standards/templates/doc-hygiene-report-template.md`
This gives doc-hygiene review output a stable, reusable format. It is necessary because documentation review becomes more actionable when the findings are reported consistently.

### `.shared/standards/templates/goal-plan-template.md`
This gives goal-planning work a reusable shape with scope, acceptance, and execution guidance. It is necessary because the repo depends on goal artifacts being complete enough to drive implementation.

### `.shared/standards/templates/pr-template.md`
This provides a provider-neutral PR narrative template aligned to the scaffold's handoff expectations. It is necessary because review quality improves when outcomes, verification, and risks are always surfaced.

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

### `.agents/agents/code-reviewer.md`
This adapter makes the correctness-and-regression review role easy to invoke from Codex-style sessions. It is necessary because the scaffold explicitly separates implementation from independent behavior review.

### `.agents/agents/complexity-reviewer.md`
This adapter exposes the simplification reviewer as a distinct role instead of folding complexity concerns into generic review. It is necessary because the scaffold wants unnecessary structure challenged by a dedicated lens.

### `.agents/agents/doc-hygiene.md`
This adapter exposes documentation drift review as a first-class pass. It is necessary because the repo treats docs as operational artifacts that need explicit maintenance, not passive leftovers.

### `.agents/agents/planner.md`
This adapter exposes a read-only planning role that can turn requests into bounded, reviewable work. It is necessary because the scaffold is intentionally goal-first rather than ad hoc.

### `.agents/agents/repo-governor.md`
This adapter provides a governance-focused lens for changes that affect repo structure, policy, or workflow boundaries. It is necessary because template repos need help guarding against quiet sprawl.

### `.agents/agents/test-strategist.md`
This adapter exposes a verification-planning role for cases where the right test shape is not obvious. It is necessary because the scaffold prefers deliberate verification over incidental testing.

### `.agents/agents/update-reporter.md`
This adapter provides a dedicated reporting role for concise delivery updates. It is necessary because the repo wants status communication to be structured and reusable instead of improvised each time.

## .agents Skill Adapters

### `.agents/skills/adr.md`
This adapter points Codex to the canonical ADR workflow when a change introduces or updates an architectural decision. It is necessary because architecture decisions need a durable path instead of being buried in implementation chatter.

### `.agents/skills/architecture-decision-check.md`
This adapter helps decide whether a change is big enough to deserve an ADR. It is necessary because teams often either over-create ADRs or skip them entirely without a lightweight checkpoint.

### `.agents/skills/doc-sync.md`
This adapter routes documentation-maintenance work to the shared doc-sync skill. It is necessary because the scaffold treats documentation updates as part of delivery rather than optional cleanup.

### `.agents/skills/goal-execute.md`
This adapter exposes the full goal execution workflow for Codex sessions. It is necessary because the scaffold's primary delivery loop is built around executing approved goals cleanly and consistently.

### `.agents/skills/goal-plan.md`
This adapter exposes the workflow for turning a request into a bounded goal artifact before implementation starts. It is necessary because the repo is explicitly designed around scoped planning-first delivery.

### `.agents/skills/llm-council.md`
This adapter exposes the structured tradeoff-pressure-testing workflow. It is necessary because some decisions benefit from deliberate disagreement before the plan hardens.

### `.agents/skills/minimal-change.md`
This adapter exposes the default bias toward small, reversible changes. It is necessary because the scaffold treats scope discipline as a core engineering control, not just a style preference.

### `.agents/skills/project-onboarding.md`
This adapter exposes the workflow for adopting the scaffold into a new real project. It is necessary because template adoption has its own repeatable setup tasks and decisions.

### `.agents/skills/resource-onboarding.md`
This adapter exposes the workflow for onboarding a contributor or agent into an already-adopted project. It is necessary because joining an existing codebase is a different problem from adopting the template itself.

### `.agents/skills/review-ready.md`
This adapter exposes the final packaging workflow for a change that is ready for review and handoff. It is necessary because the repo wants review readiness to be explicit and standardized.

### `.agents/skills/story-plan.md`
This adapter exposes the workflow for story-and-task decomposition with acceptance criteria and verification thinking. It is necessary because the scaffold supports story-sized delivery, not just loose goals.

### `.agents/skills/task-implement.md`
This adapter exposes the focused execution workflow for a single scoped task. It is necessary because many real changes are smaller than full-goal execution but still benefit from structure.

### `.agents/skills/update.md`
This adapter exposes the lightweight status-update workflow. It is necessary because the scaffold wants reporting artifacts to be consistent, concise, and durable when needed.

## .agents Overview

### `.agents/README.md`
This explains why the Codex/provider-neutral adapter layer exists and what it should and should not contain. It is necessary because the repo wants adapters to stay thin instead of silently becoming alternate authorities.

## .claude Agent Adapters

### `.claude/agents/code-reviewer.md`
This adapter makes the correctness-and-regression review role easy to invoke from Codex-style sessions. It is necessary because the scaffold explicitly separates implementation from independent behavior review.

### `.claude/agents/complexity-reviewer.md`
This adapter exposes the simplification reviewer as a distinct role instead of folding complexity concerns into generic review. It is necessary because the scaffold wants unnecessary structure challenged by a dedicated lens.

### `.claude/agents/doc-hygiene.md`
This adapter exposes documentation drift review as a first-class pass. It is necessary because the repo treats docs as operational artifacts that need explicit maintenance, not passive leftovers.

### `.claude/agents/planner.md`
This adapter exposes a read-only planning role that can turn requests into bounded, reviewable work. It is necessary because the scaffold is intentionally goal-first rather than ad hoc.

### `.claude/agents/repo-governor.md`
This adapter provides a governance-focused lens for changes that affect repo structure, policy, or workflow boundaries. It is necessary because template repos need help guarding against quiet sprawl.

### `.claude/agents/test-strategist.md`
This adapter exposes a verification-planning role for cases where the right test shape is not obvious. It is necessary because the scaffold prefers deliberate verification over incidental testing.

### `.claude/agents/update-reporter.md`
This adapter provides a dedicated reporting role for concise delivery updates. It is necessary because the repo wants status communication to be structured and reusable instead of improvised each time.

## .claude Skill Adapters

### `.claude/skills/adr/SKILL.md`
This adapter points Codex to the canonical ADR workflow when a change introduces or updates an architectural decision. It is necessary because architecture decisions need a durable path instead of being buried in implementation chatter.

### `.claude/skills/architecture-decision-check/SKILL.md`
This adapter helps decide whether a change is big enough to deserve an ADR. It is necessary because teams often either over-create ADRs or skip them entirely without a lightweight checkpoint.

### `.claude/skills/doc-sync/SKILL.md`
This adapter routes documentation-maintenance work to the shared doc-sync skill. It is necessary because the scaffold treats documentation updates as part of delivery rather than optional cleanup.

### `.claude/skills/goal-execute/SKILL.md`
This adapter exposes the full goal execution workflow for Codex sessions. It is necessary because the scaffold's primary delivery loop is built around executing approved goals cleanly and consistently.

### `.claude/skills/goal-plan/SKILL.md`
This adapter exposes the workflow for turning a request into a bounded goal artifact before implementation starts. It is necessary because the repo is explicitly designed around scoped planning-first delivery.

### `.claude/skills/llm-council/SKILL.md`
This adapter exposes the structured tradeoff-pressure-testing workflow. It is necessary because some decisions benefit from deliberate disagreement before the plan hardens.

### `.claude/skills/minimal-change/SKILL.md`
This adapter exposes the default bias toward small, reversible changes. It is necessary because the scaffold treats scope discipline as a core engineering control, not just a style preference.

### `.claude/skills/project-onboarding/SKILL.md`
This adapter exposes the workflow for adopting the scaffold into a new real project. It is necessary because template adoption has its own repeatable setup tasks and decisions.

### `.claude/skills/resource-onboarding/SKILL.md`
This adapter exposes the workflow for onboarding a contributor or agent into an already-adopted project. It is necessary because joining an existing codebase is a different problem from adopting the template itself.

### `.claude/skills/review-ready/SKILL.md`
This adapter exposes the final packaging workflow for a change that is ready for review and handoff. It is necessary because the repo wants review readiness to be explicit and standardized.

### `.claude/skills/story-plan/SKILL.md`
This adapter exposes the workflow for story-and-task decomposition with acceptance criteria and verification thinking. It is necessary because the scaffold supports story-sized delivery, not just loose goals.

### `.claude/skills/task-implement/SKILL.md`
This adapter exposes the focused execution workflow for a single scoped task. It is necessary because many real changes are smaller than full-goal execution but still benefit from structure.

### `.claude/skills/update/SKILL.md`
This adapter exposes the lightweight status-update workflow. It is necessary because the scaffold wants reporting artifacts to be consistent, concise, and durable when needed.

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

### `planning/goals/README.md`
This explains the purpose and minimum contents of durable goal artifacts. It is necessary because the repo's planning-first workflow depends on contributors knowing what a usable goal plan looks like.

### `planning/milestones/README.md`
This explains how milestone, sprint, story, and task planning should be organized in the repo. It is necessary because structured delivery planning only scales when the artifact layout is predictable.

### `planning/milestones/sprints/user-stories/README.md`
This explains the expected folder and file shape for story-sized planning work. It is necessary because story decomposition is one of the scaffold's supported planning modes and needs a discoverable convention.

### `planning/reviews/README.md`
This explains when and how durable review artifacts should live under planning. It is necessary because not every review needs to persist, but the repo wants a clear home for the ones that do.

### `planning/scripts/ado_update.py`
This is the executable backbone of the optional Azure DevOps mirror workflow. It is necessary because the scaffold offers a real planning integration, not just documentation about one.

### `planning/standards/collaborator_update.md`
This gives contributor- or workstream-specific updates a lightweight repeatable structure. It is necessary because concise status reporting is more useful when readers know where to look for the same information each time.

### `planning/standards/project_health.md`
This gives project-health reporting a lightweight standard shape. It is necessary because leadership-style updates need to be scannable and comparable over time.

### `planning/standards/sprint_review.md`
This gives sprint-level review output a reusable structure. It is necessary because recurring cadence artifacts are easier to maintain when they are templated.

### `planning/standards/standup_review.md`
This gives standup-style updates a durable but very lightweight format. It is necessary because not every update deserves a full story artifact, but repeated status still benefits from structure.

### `planning/standards/story_update.md`
This gives branch- or story-sized delivery updates a reusable structure. It is necessary because story work is the repo's default delivery unit and needs a clear reporting shape.

### `planning/standards/task_update.md`
This gives task-level progress updates a standard shape. It is necessary because even small work items are easier to hand off when their current state is reported consistently.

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
