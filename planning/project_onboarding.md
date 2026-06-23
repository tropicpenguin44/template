---
code_reference_system: github
repo_url: <repository-url>
project_owner: <project-owner-email>
ado_project:
ado_team:
starting_iteration:
iteration_schedule: []
contributors: []
---

# Project Onboarding

Status: template

This file is the machine-readable onboarding surface for project-specific automation preferences.

Populate it when the template is adopted for a real project. Leave optional fields blank if the project does not use them yet.

## Canonical Fields

- `code_reference_system`
  Use `github` or `ado` so automation can build commit and PR links consistently.
- `repo_url`
  Base URL for commit and PR links.
- `project_owner`
  Default human owner for planning and onboarding context.
- `ado_project`
  Optional Azure DevOps project name.
- `ado_team`
  Optional Azure DevOps team name.
- `starting_iteration`
  Optional default iteration path for board-linked planning.
- `iteration_schedule`
  Optional list of sprint or iteration windows.
- `contributors`
  Optional contributor roster for planning and reporting automation.

## Contributor Entry Shape

Use entries like:

```yaml
contributors:
  - name: <full-name>
    role: <role-name>
    email: <email-address>
    daily_capacity_hours: 6
```

## Iteration Schedule Shape

Use entries like:

```yaml
iteration_schedule:
  - iteration_path: <project>\<iteration>
    start_date: YYYY-MM-DD
    end_date: YYYY-MM-DD
```
