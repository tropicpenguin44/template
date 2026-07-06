# Skill: `project-implementation`

## Purpose

Turn a project brief into a fully scoped, council-approved project repo: charter, technology stack, milestones, task groups ready for `feature-implementation`, durable architecture docs, eval bench, external-system setup, ADO work items, and a scaffold PR into the remote's main branch.

The orchestrating session runs the stages in order. Planning stages iterate with the user; once the charter is approved, execution stages run without approval prompts.

## Inputs

- a project brief (markdown file or prose) describing the problem, constraints, and desired outcome
- the `bsg-standard` template as the scaffold source
- `.shared/standards/planning-artifact-naming.md` for IDs and paths
- `.shared/standards/repo-layout.md` for the single-vs-workspace layout decision

## Autonomy Contract

There are two user gates: Stage 1 charter approval and Stage 6 external-systems input (credentials and system access only the user can provide). Everything else — scaffold, docs, work items, remote push, PR — is pre-approved by invocation.

## Stages

### Stage 1 — Charter

1. Read the brief. Identify the problem, users, constraints, integration landscape, and success definition.
2. Write the project charter to `docs/project_brief.md` in the new repo's working copy (draft locally first if the repo does not exist yet) using `.shared/standards/templates/project-charter-template.md`: problem statement, outcomes, non-goals, constraints, external dependencies, risks, and project-level acceptance criteria with eval expectations.
3. Propose the full technology stack with alternatives considered: languages, frameworks, data stores, hosting, external SaaS/APIs, auth, observability. State monthly cost estimates for anything metered.
4. Propose the repo layout per `.shared/standards/repo-layout.md`: `single` (default) or `workspace` with the app repos named (e.g. separate frontend and backend repos). Deployment or hosting constraints that force separate repos belong in the charter's constraints.
5. **User gate:** iterate on charter + stack + layout with the user until approved.

### Stage 2 — Council review

1. Dispatch five `council-reviewer` agents in parallel — one per project persona in `.shared/standards/council-personas.md` (cfo, cto, cracked-engineer, seasoned-vet, operator) — against the charter and stack.
2. Dispatch `council-synthesizer`; apply the revision list; rerun up to three rounds. Unresolved objections after round three go to the user.
3. Record the final synthesis in the charter's `Council Review` section.

### Stage 3 — Repo scaffold

1. Initialize the project repo from the `bsg-standard` template (copy without `.git`, `git init`, initial commit).
2. Fill the adopted-project placeholders: `docs/project_context.md`, `docs/current_architecture.md`, `docs/schemas.md`, `docs/runtime_runbook.md`, `planning/project_onboarding.md`, `planning/repos.md` (approved layout and repo table), README identity.
3. Single layout: tailor `src/` to the approved stack; remove template starter areas the project will not use.
4. Workspace layout: create each app repo under `apps/<name>/` (`git init`, seed from `.shared/templates/app-repo/`, fill placeholders, stack-specific structure and `.gitignore` additions), and remove the workspace `src/` skeleton — code lives in the app repos.

### Stage 4 — Delivery plan

1. Define milestones as folders (`planning/milestones/M*-{stub}/M*-{stub}.md` from the milestone template): the major success steps, each with outcome and exit criteria.
2. Define sprints within each milestone folder (`M*-{stub}/S*-{stub}/S*-{stub}.md` from the sprint template) and user stories within each sprint folder (`S*-{stub}/U*-{stub}/U*-{stub}.md` from the story template), each story scoped so `feature-implementation` can pick it up directly: outcome, acceptance criteria, eval criteria, dependencies.
3. Recommend the eval bench in the charter: what measures project success (test suites, benchmark datasets, held-out sets, visual checks), how it is set up, and which criteria gate which milestones.

### Stage 5 — Architecture docs and review gates

1. Write `docs/current_architecture.md` as the durable architectural framework: components, data flow, external systems, and a stable architecture diagram (Mermaid).
2. Record foundational decisions as ADRs via the `adr` skill (stack choice, data store, integration pattern).
3. Mark review milestones in the milestone files: which milestones end in a human review gate and what evidence that review needs.

### Stage 6 — External systems and data

1. **User gate:** present the checklist of external systems to configure (databases, tenants, API registrations, networking) and collect what only the user can provide.
2. Define database schemas in `docs/schemas.md`; write migration scaffolds where the stack uses them.
3. Store credentials in `.env` (gitignored) or the project's key vault; update `.env.template` with every required variable, values blank.
4. Document the final tech stack and external configuration in `docs/project_context.md` and the runbook.

### Stage 7 — Tracking

1. Fill `planning/ado_config.md` and `planning/project_onboarding.md` for the ADO mirror (organization, project, team, iterations) if the project uses ADO.
2. Run `py planning/scripts/ado_update.py validate`, fix findings, then `apply` to create milestone/story work items.

### Stage 8 — Remote and scaffold PR

1. Create or connect the remote for every repo in `planning/repos.md` — the project repo in the single layout; the workspace repo plus each app repo in the workspace layout — recording remotes in the manifest, and push each default-branch baseline.
2. Push the scaffold work on a `story/scaffold` branch and dispatch `release-scribe` to open the PR into main with the charter summary, architecture diagram link, delivery plan, and ADO links; run `pr-transition` where configured. Workspace layout: one scaffold PR per repo that received scaffold work, cross-linked.
3. Report: repo URL(s), PR URL(s), milestone/story inventory with ADO links, eval bench summary, and the external-system items still pending user action.

## Expected Output

A new repo scaffolded from `bsg-standard` with an approved charter, council-reviewed stack, milestone and story plans consumable by `feature-implementation`, durable architecture docs with a diagram, configured tracking, and a scaffold PR.

## Stop Conditions

Stop after Stage 8's report. Stop early and escalate when: the user rejects the charter, council objections survive three rounds, or required external access is unavailable and blocks a stage's output.
