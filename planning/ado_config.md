---
organization: <ado-organization>
project: <ado-project>
default_team: <ado-team>
base_url: https://dev.azure.com/<ado-organization>/<ado-project>
default_area_path: <ado-project>\<ado-team>
default_project_code:
default_parent_project_id:
default_iteration_path:
iteration_path_strategy: explicit_item_path
sync_roots:
  - planning/milestones/sprints/user-stories/**/*.md
auth_env_var: ADO_PAT
audit_dir: planning/ado-sync
state_map:
  planned: New
  in_progress: Active
  in_qa: In QA
  blocked: Active
  done: Closed
  cancelled: Removed
pr_transition_map:
  opened: in_progress
  merged: done
  abandoned: planned
---

# Azure DevOps Config

Status: optional template

This file is the repository-side contract for teams that choose to mirror planning artifacts into Azure DevOps.

If the adopted project does not use the ADO mirror workflow, this file can remain unused or be removed during project tailoring.

## What Belongs Here

- the ADO organization, project, and default team
- default area and iteration behavior
- repo paths that should be considered for mirroring
- status and PR transition mappings
- authentication environment variable name
- optional audit-report destination

## Source Of Truth

- Repository planning files remain authoritative for planning intent.
- Azure DevOps is a mirror and reporting surface, not the primary authoring system.
- Mirror metadata written back into repo files is operational metadata, not planning intent.

## Required Metadata For Syncable Files

Each syncable planning artifact should provide:

- `repo_key`
- `title`
- `status`
- `owner`
- `ado_sync`
- `ado_work_item_type`
- `ado_area_path`
- `ado_iteration_path`

Optional fields depend on work-item type and local workflow, but commonly include:

- `ado_parent_key`
- `ado_tags`
- `start_date`
- `due_date`
- `story_points`
- `original_estimate_hours`
- `remaining_work_hours`
- `completed_work_hours`

## Validation

Use `py planning/scripts/ado_update.py validate` before relying on the config in a live project.
