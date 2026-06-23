# Skill: `llm-council`

## Purpose

Pressure-test a meaningful project decision or tradeoff through five deliberately different lenses, then record a synthesis that can inform planning before implementation starts.

This repo uses the council as a planning aid, not as a mandatory universal workflow.

## When To Use

Use this skill when:

- a goal includes a real tradeoff with meaningful downside if chosen badly
- multiple reasonable implementation or product directions exist
- the planner wants structured disagreement before locking scope
- the team wants a durable record of how a major decision was pressure-tested

Do not use this skill when:

- the task is small and already well-bounded
- there is no genuine decision to make
- the request is mostly factual lookup or straightforward execution
- the council would add ceremony without changing the decision quality

## The Five Council Lenses

- `Contrarian`
  Looks for failure modes, missing constraints, and hidden downside.
- `First Principles Thinker`
  Reframes the problem and challenges the assumptions in the question itself.
- `Expansionist`
  Looks for upside, leverage, and larger opportunity.
- `Outsider`
  Evaluates the decision with fresh eyes and no domain assumptions.
- `Executor`
  Focuses on implementation reality, sequencing, and the fastest practical path.

## Lightweight Repo Pattern

For this repo, keep the council simple:

1. Frame the decision clearly.
2. Generate five short lens-specific opinions.
3. Write one synthesis opinion that states:
   - where the council agrees
   - where it clashes
   - what the planning artifact should do with that disagreement
4. Store only the durable summary in the goal document unless deeper transcript detail is truly needed.

Do not create a heavy transcript by default.

## Goal-Planning Integration

When a goal contains a meaningful tradeoff, record the council output in the goal doc under a dedicated section:

- decision under review
- contrarian opinion
- first principles opinion
- expansionist opinion
- outsider opinion
- executor opinion
- synthesis opinion
- planning impact

The purpose is not to preserve five essays. The purpose is to ensure the goal reflects the strongest objections, reframes, upside, outsider clarity check, and execution constraints before coding begins.

## Expected Output

A concise council result that helps the planner improve the goal by tightening scope, clarifying tradeoffs, or changing the recommended approach.

## Stop Conditions

Stop when the council has either:

- surfaced a better framing or stronger implementation choice, or
- confirmed that the current plan is already sound enough to proceed

If the council produces no material new insight, record that briefly and keep the goal lean.
