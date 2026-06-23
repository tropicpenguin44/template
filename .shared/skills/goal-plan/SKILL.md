# Skill: `goal-plan`

## Purpose

Turn a new feature, bugfix, or scoped change request into a goal document under `planning/goals/` that is ready to drive an implementation loop.

## Trigger Conditions

Use this skill when:

- a user asks to plan a feature or bugfix before coding
- the change needs a durable implementation brief rather than ad hoc chat planning
- the resulting plan should be executable by a follow-on goal implementation loop

Do not use this skill for tiny one-line fixes that can safely be implemented without a durable planning artifact.

## Inputs

- requested feature, bugfix, or change
- desired outcome and non-goals
- known touched areas, constraints, blockers, or dependencies
- repo context from `AGENTS.md`, `docs/`, `planning/`, and relevant code paths

## Supporting Files

- `.shared/standards/templates/goal-plan-template.md`
  Use as the default structure for the goal document.
- `.shared/standards/planning-artifact-naming.md`
  Use for canonical goal artifact naming and placement.
- `.shared/skills/minimal-change/SKILL.md`
  Use to recommend a narrow implementation mode when appropriate.
- `.shared/skills/task-implement/SKILL.md`
  Use when the resulting goal should later execute as one or more scoped task steps.
- `.shared/skills/llm-council/SKILL.md`
  Use when the goal contains a meaningful tradeoff that benefits from a five-lens pressure-test.
- `.shared/agents/code-reviewer/SPEC.md`
  Use to define correctness review expectations inside acceptance criteria and done criteria.
- `.shared/agents/complexity-reviewer/SPEC.md`
  Use to define simplification review expectations inside acceptance criteria and done criteria.
- `AGENTS.md`
  Use for repo-wide workflow, verification, documentation, and safety constraints.

## Procedure

1. Confirm the requested outcome, scope boundary, likely touched areas, and intended user-visible result.
2. Read the smallest useful set of files needed to ground the request in the current repo.
3. Choose or create the target artifact path under `planning/goals/` using the `G-0001-{stub}.md` naming convention from the shared naming standard.
4. Restate the request as a bounded goal with explicit in-scope and out-of-scope edges.
5. Define the proposed implementation at a practical level:
   - likely files or areas
   - likely approach
   - review focus areas
   - dependent workstreams
   - blockers, open questions, and risks
6. If the goal includes a meaningful tradeoff, run `llm-council` and record only the durable council summary in the `Council Review` section of the goal doc.
7. Write concrete acceptance criteria. Always include:
   - functional or behavior criteria
   - verification criteria
   - `code-reviewer` pass or explicit resolution of findings
   - `complexity-reviewer` pass or explicit resolution of findings
8. Write a clear definition of done that includes:
   - implementation completed within scope
   - verification completed or explicitly justified
   - docs updated or intentionally skipped with reason
   - goal document updated with completion evidence
   - commit message draft prepared
   - PR message draft prepared from the repo template
9. Recommend the execution mode for the follow-on implementation loop:
   - prefer `minimal-change` when narrow reuse-first execution is appropriate
   - otherwise point to `task-implement` for a more explicit single-task execution path
10. Produce or update the goal document so a follow-on execution skill can pick it up without re-planning.

## Expected Output

A goal document under `planning/goals/` that includes:

- clear scope and non-goals
- proposed implementation
- review items
- issues, blockers, and dependent workstreams
- council review when the decision warrants it
- acceptance criteria
- definition of done
- execution-mode recommendation

## Stop Conditions

Stop when the goal document is specific enough that a follow-on execution skill can execute it without inventing new scope.

Pause and escalate when:

- the request actually contains multiple unrelated outcomes
- a material governance or architecture decision cannot be inferred safely
- required constraints are missing and assumption would create significant risk
