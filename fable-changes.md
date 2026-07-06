# Fable Review: Production-Readiness Pass

Date: 2026-07-05
Scope: full review of the `bsg-standard` scaffold plus cleanup changes. All changes are uncommitted in the working tree on `feature/planning-deliverables-develop`, per the repo's approval-gate policy.

## What This Repo Is

`bsg-standard` is a reusable repository template for AI-assisted delivery. Its core design is sound and consistent: one canonical contract (`AGENTS.md`), canonical workflows and specs in `.shared/`, thin provider adapters in `.claude/` and `.agents/`, durable knowledge in `docs/`, delivery state in `planning/`, an orchestration-first `src/` skeleton, and self-checking scripts (`repo_health.py`, `doc_sync_check.py`) that enforce the structure. The review found no problems with that architecture — the issues were all in execution details that would bite the first adopter on a fresh machine.

## Security Flag (Action Required)

`.env` in the working tree contains a real Azure DevOps Personal Access Token. Good news: `.env` is gitignored and was **never committed** on any branch (verified with `git log --all -- .env`). However, the token sits in plaintext on disk and has now been exposed to local AI tooling sessions. **Rotate that PAT in Azure DevOps** and treat the current value as compromised. Nothing in this review copied the value anywhere.

## Bugs Fixed

### 1. UTF-8 BOMs were breaking the repo's own tooling (34 files)

34 tracked files (docs, skills, templates, and even the Python scripts) started with a UTF-8 byte-order mark — classic PowerShell `Out-File` residue. This was not cosmetic:

- `py planning/scripts/ado_update.py validate` failed on the pristine template with "planning/ado_config.md is missing YAML frontmatter" — the file *has* frontmatter; the BOM in front of the opening `---` broke the parser.
- A BOM before `---` similarly prevents Claude Code from reading skill frontmatter, which is why several `.claude` skills showed up with fallback descriptions.

All BOMs were stripped, and `ado_update.py validate` now passes out of the box. A new `.gitattributes` (`* text=auto`) normalizes line endings so encoding drift is prevented at the Git layer going forward.

### 2. `CLAUDE.md` pointed at a machine-specific, wrong path

The link to the canonical contract was `/c:/Dev/bsg-standard/AGENTS.md` — an absolute path from a previous machine layout that doesn't exist (the repo lives under `C:\Dev\work-proj\`). For a template that gets copied into new repos, any absolute path is broken by definition. Fixed to a relative `./AGENTS.md`. The repo's own `doc_sync_check.py` was already flagging this as an error; the checks are now clean.

### 3. `.claude/agents` used the wrong frontmatter key, silently granting full tool access

All seven Claude agent adapters declared tools under `allowed-tools:`, but Claude Code subagents use `tools:`. The wrong key is ignored, meaning the deliberately read-only roles (`planner`, `code-reviewer`, `complexity-reviewer`, `repo-governor`, `test-strategist`) actually ran with **all tools, including Edit and Write** — defeating the scaffold's separation-of-duties design. Fixed to `tools:` with comma-separated values.

### 4. Six Claude skills had no frontmatter at all

`goal-execute`, `goal-plan`, `llm-council`, `project-onboarding`, `resource-onboarding`, and `update` had no YAML frontmatter, so Claude Code fell back to generic titles like "Claude Skill Adapter: goal-plan" as their trigger descriptions — which badly hurts skill auto-selection. All 13 skills now have consistent `name`, `description`, and `allowed-tools` frontmatter. `update-reporter` (agent) got the same treatment.

### 5. Stale tool names in tool allowlists

Frontmatter referenced `LS` and `MultiEdit`, which no longer exist as Claude Code tools. Allowlists now use the current set (`Read`, `Glob`, `Grep`, `Edit`, `Write`, `Bash`), with read-only roles getting the read-only subset.

### 6. Copy-paste errors in `JUSTIFICATION.md`

Three entries in the `.claude` sections described the adapters as being for "Codex sessions" (copied from the `.agents` sections). Corrected to Claude.

## Documentation Improvements

### Missing setup step

Neither `README.md` nor `ONBOARDING.md` ever said to install dependencies, yet the documented validation commands (`ado_update.py validate`, pytest) fail on a fresh machine without `pip install -r requirements.txt`. README now has a **Setup** section (venv + requirements install), and ONBOARDING's "Verify The Template State" step points to it.

### Consistent, honest validation instructions

- README previously told everyone to run `ado_update.py validate` unconditionally while ONBOARDING correctly called it ADO-only. README now groups the ADO commands under the optional mirror workflow, matching ONBOARDING.
- `py -B -m pytest` was added to both validation lists (the test suite existed but no doc told adopters to run it). The `-B` flag matters: without it, pytest compiles `tests/conftest.py` into `__pycache__`, which `repo_health.py` then flags as an error.

### GitHub SSH guide moved out of ONBOARDING

`ONBOARDING.md` is the template's philosophy and operating-model document, but roughly a third of it (123 lines) was a step-by-step GitHub SSH key/commit-signing machine-setup guide. That content is durable shared procedure, so it moved to `.shared/standards/github-ssh-setup.md` (where the other policies live), with a short pointer left in ONBOARDING. `JUSTIFICATION.md` gained entries for the new standard and for `.gitattributes`.

## Verification

All run from the repo root after the changes:

| Check | Result |
|---|---|
| `py -B .shared/scripts/repo_health.py` | 0 errors, 0 warnings, 0 suggestions |
| `py -B .shared/scripts/doc_sync_check.py` | 0 errors, 0 warnings, 0 suggestions |
| `py -B -m pytest` (isolated venv with `requirements.txt`) | 12 passed |
| `py planning/scripts/ado_update.py validate` | passes (previously failed on the pristine template) |

## Recommendations Not Acted On

- **Rotate the ADO PAT** in `.env` (see the security flag above). Only you can do this in the ADO portal.
- **Branch hygiene:** the repo carries local backup branches (`backup_pre_resign_develop_pr`, `backup_pre_ssh_signing`, `backup_pre_verified_email_resign`) and several stale `feature/planning-deliverables-template*` remotes. Since adoption is copy-without-`.git`, these don't leak into new projects, but pruning them would keep the template repo itself tidy.
- **CI enforcement:** `.shared/standards/hooks-and-ci-policy.md` correctly says local hooks aren't sufficient governance, but nothing actually runs `repo_health.py` / `doc_sync_check.py` / pytest automatically. A minimal CI workflow (GitHub Actions and/or an ADO pipeline YAML shipped as an optional template) would turn the scaffold's self-checks into a real gate. This felt like a scope decision for the owner rather than a unilateral addition.
- **`.claude/hooks/` is an empty placeholder** (README only). Fine to keep, but if a first advisory hook is ever wanted, a `doc_sync_check.py` PostToolUse hook on markdown edits would be the natural candidate.
