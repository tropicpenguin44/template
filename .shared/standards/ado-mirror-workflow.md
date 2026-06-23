# ADO Mirror Workflow

## Purpose

Define how repository planning artifacts mirror into Azure DevOps while the repository remains the authoritative planning system.

## Decision Summary

- Repository files under `planning/` are the source of truth for planning intent, scope, status, and acceptance criteria for mirrored delivery artifacts.
- Azure DevOps is a mirrored delivery and reporting surface, not a peer authoring system.
- Sync must be explicit, repeatable, and auditable.
- Drift must be surfaced for human resolution instead of being silently overwritten.

## Scope

This workflow applies to planning artifacts that are intentionally mirrored into Azure DevOps work items, including:

- story plans
- task plans
- review or status artifacts that the team decides to publish into Azure DevOps fields or comments

## Comment Publishing Conventions

When commit or PR comments are published back to Azure DevOps:

- task comments should reference the task's `repo_key` or `ado_display_key`
- commit comments should include a human commit number plus a direct commit link
- commit summaries should stay to one or two sentences
- user story PR comments should include the PR number, a direct PR link, a clear deliverable summary, and a demonstrated checklist of passed acceptance criteria
- project-level preferences such as link provider, repo URL, owner, team, iteration, and contributor capacity should come from `planning/project_onboarding.md`

This workflow does not require every file under `planning/` to sync. Files may opt out when they are local-only notes, research, or temporary working material.

## Source Of Truth Rules

### Authoritative In Repo

The following fields must be authored and maintained in repository planning files:

- title
- goal or description
- scope or task body
- acceptance criteria
- status
- owner or assignee intent
- ordering or parent-child relationships
- iteration intent
- tags or classification needed for planning
- date and estimation fields required by the mirrored work item type

### Managed By ADO

The following values may originate from Azure DevOps and be written back into repo metadata or sync artifacts:

- Azure DevOps work item ID
- Azure DevOps work item URL
- last synced revision number
- last successful sync timestamp
- sync result or error status

ADO-managed values are mirror metadata only. They do not override planning intent stored in repo-authored fields.

## Syncable Planning Metadata

Each syncable planning file should expose enough structured metadata for automation to map it to a work item. The preferred metadata set is:

- `ado_sync`: `enabled` or `disabled`
- `ado_work_item_type`: for example `User Story`, `Task`, or `Bug`
- `ado_area_path`
- `ado_iteration_path`
- `ado_parent_key`: repo identifier for the parent item when applicable
- `ado_tags`: comma-separated or list-style tags
- `ado_work_item_id`: optional until first successful create
- `ado_work_item_url`: optional until first successful create
- `ado_last_synced_at`: automation-managed
- `ado_last_synced_revision`: automation-managed
- `ado_sync_status`: automation-managed summary such as `clean`, `pending`, or `conflict`

The corresponding repo-authored planning identifiers should remain stable and human-readable:

- milestone ID such as `M1`
- sprint ID such as `S1.1`
- story ID such as `U1.1.1`
- task ID such as `T1.1.1.1`
- status
- owner
- goal
- scope
- acceptance criteria

## Mapping Model

The mirror process should map repository planning fields to Azure DevOps fields using the contract in `planning/ado_config.md`.

Default mapping expectations:

- repo title maps to ADO title
- repo goal and scope map to ADO description
- repo acceptance criteria map to the ADO acceptance criteria field when available, otherwise a dedicated description section
- repo start and due dates map to the corresponding ADO schedule fields
- repo status maps through an explicit state mapping table
- repo owner intent maps to the ADO assigned-to field when the identity is resolvable
- repo parent-child relationships map to ADO links
- repo tags map to ADO tags
- repo estimation fields map to the corresponding ADO process fields for story points, original estimate, and remaining work

## Standard Required Fields By Work Item Type

Unless a project-specific override is documented in `planning/ado_config.md`, use these minimum mirror requirements:

### User Story

- description: 1-2 sentences
- acceptance criteria: 3-5 short bullet sentences
- start date: usually the sprint Monday in week 1
- due date: usually the sprint Friday in week 2
- project code: project-specific default from config
- parent project: project-specific default from config
- story points: usually `2` or `3` for sprint-level stories, `5` to `8` for multi-sprint stories, and `13` for evergreen stories

### Task

- original estimate must be populated
- remaining work or hours remaining must be populated

## Sync Direction

The default sync direction is repo to ADO.

Allowed read-before-write behavior from ADO:

- fetch the current work item revision
- confirm the current remote field values
- detect whether the remote item changed since the last successful sync
- discover IDs and URLs for already-linked items

Disallowed automatic behavior:

- silently treating ADO edits as authoritative over repo planning fields
- overwriting repo-authored fields from ADO without explicit human review
- creating fallback mappings that bypass missing repo metadata

## Sync Cadence

Use explicit sync events rather than background syncing:

1. after a story or task plan is created and ready to publish
2. after meaningful planning updates such as status, owner, scope, or acceptance-criteria changes
3. before sprint or review reporting that depends on Azure DevOps accuracy
4. optionally in CI as a validation-only dry run

Default operating mode should be dry run first, then apply once the change set is reviewed.

## Conflict Handling

A conflict exists when both of these are true:

- the repo file changed since the last successful sync
- the linked ADO item also changed in an authoritative field since the last successful sync

When a conflict is detected:

1. do not overwrite either side automatically
2. mark the item as `conflict`
3. emit a sync report that names the file, work item, fields in conflict, and last known revisions
4. require a human to reconcile the repo file and then rerun sync

If the ADO change only touches non-authoritative mirror metadata, the sync may proceed and refresh the metadata in repo-managed sync output.

## Audit Trail

Every sync run should produce a concise report that records:

- run timestamp
- operator or automation identity
- dry-run versus apply mode
- files considered
- work items created, updated, skipped, or conflicted
- remote revisions read
- errors and follow-up actions

The report may be emitted directly in command output or CI logs instead of being stored in the repo.

## Workflow Expectations For `ado_update.py`

The ADO update script should eventually support these phases:

1. validate required config and planning metadata
2. build a proposed mirror plan
3. emit a dry-run report
4. apply changes only when explicitly requested
5. write an audit summary for the run

Until live sync exists, the script should at minimum validate the documented contract and clearly report that apply behavior is still pending.

## Implementation Backlog

- update planning templates so syncable artifacts expose the preferred metadata fields
- teach `planning/scripts/ado_update.py` to parse planning metadata and content sections
- add richer command or CI output for sync summaries when needed
- add Azure DevOps authentication and revision-aware update logic
- add CI validation that checks mirror readiness without performing live updates
