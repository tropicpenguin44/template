from __future__ import annotations

import importlib.util
import json
import shutil
import sys
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

from openpyxl import Workbook


MODULE_PATH = Path(__file__).resolve().parents[2] / "planning" / "scripts" / "ado_update.py"
SPEC = importlib.util.spec_from_file_location("ado_update_module", MODULE_PATH)
ado_update = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = ado_update
SPEC.loader.exec_module(ado_update)


CONFIG_TEXT = """---
organization: ExampleOrg
project: ExampleProject
default_team: Example Team
base_url: https://dev.azure.com/ExampleOrg/ExampleProject
default_area_path: ExampleProject
default_iteration_path:
iteration_path_strategy: explicit_item_path
sync_roots:
  - planning/milestones/sprints/user-stories/**/*.md
  - planning/milestones/sprints/user-stories/tasks/**/*.md
audit_dir: planning/ado-sync
auth_env_var: ADO_PAT
state_map:
  planned: New
  in_progress: Active
  blocked: Active
  done: Closed
  cancelled: Removed
pr_transition_map:
  opened: in_progress
  merged: done
  abandoned: planned
---

# Azure DevOps Config
"""

STORY_TEXT = """---
repo_key: U1.1.1
title: Align Story Metadata
status: planned
owner: Taylor Owner
ado_sync: enabled
ado_work_item_type: User Story
ado_area_path: ExampleProject
ado_iteration_path: ExampleProject\\2026.12
ado_tags:
  - planning
story_points: 3
ado_work_item_id:
ado_work_item_url:
ado_last_synced_at:
ado_last_synced_revision:
ado_last_synced_hash:
ado_sync_status: pending
---

# Story Plan: U1.1.1 Align Story Metadata

## Outcome

- User story: Build an ADO bridge.
- Desired result: Repo stories sync cleanly.

## Scope

- In scope: metadata parsing and sync.

## Acceptance Criteria

- [ ] Story metadata is parsed.
- [ ] Acceptance criteria reach ADO.
"""

TASK_TEXT = """---
repo_key: T1.1.1.1
title: Add CLI Commands
status: planned
owner: Taylor Owner
ado_sync: enabled
ado_work_item_type: Task
ado_area_path: ExampleProject
ado_iteration_path: ExampleProject\\2026.12
ado_parent_key: U1.1.1
ado_tags:
  - planning
ado_work_item_id:
ado_work_item_url:
ado_last_synced_at:
ado_last_synced_revision:
ado_last_synced_hash:
ado_sync_status: pending
---

# Task Spec: T1.1.1.1 Add CLI Commands

## Goal

- Outcome for this task: add a working ADO CLI.

## Scope

- In scope: dry-run and apply.

## Acceptance Criteria

- [ ] CLI supports validate and apply.
"""


class FakeClient:
    def __init__(self) -> None:
        self.comments: list[tuple[int, str]] = []
        self.updated: list[tuple[int, list[dict[str, object]]]] = []
        self.created: list[list[dict[str, object]]] = []
        self.existing = {
            93011: {
                "id": 93011,
                "rev": 7,
                "fields": {
                    "System.Title": "Align Story Metadata",
                    "System.Description": "<p>old</p>",
                    "Microsoft.VSTS.Common.AcceptanceCriteria": "<ul><li>old</li></ul>",
                    "System.State": "New",
                    "System.AreaPath": "ExampleProject",
                    "System.IterationPath": "ExampleProject\\2026.12",
                    "System.AssignedTo": {"displayName": "Taylor Owner"},
                    "System.Tags": "planning",
                    "Microsoft.VSTS.Scheduling.StoryPoints": 3.0,
                },
                "relations": [],
            },
            93303: {
                "id": 93303,
                "rev": 4,
                "fields": {
                    "System.Title": "Add CLI Commands",
                    "System.Description": "<p>old task</p>",
                    "System.State": "New",
                    "System.AreaPath": "ExampleProject",
                    "System.IterationPath": "ExampleProject\\2026.12",
                    "System.AssignedTo": {"displayName": "Taylor Owner"},
                    "System.Tags": "planning",
                },
                "relations": [],
            },
        }

    def get_work_item(self, work_item_id: int) -> dict[str, object]:
        return json.loads(json.dumps(self.existing[work_item_id]))

    def update_work_item(self, work_item_id: int, patch: list[dict[str, object]]) -> dict[str, object]:
        self.updated.append((work_item_id, patch))
        current = self.existing[work_item_id]
        current["rev"] = int(current["rev"]) + 1
        return json.loads(json.dumps(current))

    def create_work_item(self, work_item_type: str, patch: list[dict[str, object]]) -> dict[str, object]:
        self.created.append(patch)
        return {"id": 99999, "rev": 1, "fields": {}, "relations": []}

    def add_comment(self, work_item_id: int, text: str) -> dict[str, object]:
        self.comments.append((work_item_id, text))
        return {"id": 1, "text": text}


class AdoUpdateTests(unittest.TestCase):
    def setUp(self) -> None:
        temp_root = Path("C:/Dev/bsg-standard/tests/test_outputs")
        temp_root.mkdir(parents=True, exist_ok=True)
        self.repo_root = temp_root / f"ado_update_{uuid.uuid4().hex}"
        self.repo_root.mkdir(parents=True, exist_ok=True)
        (self.repo_root / "planning" / "scripts").mkdir(parents=True)
        (self.repo_root / "planning" / "ado-sync").mkdir(parents=True)
        (self.repo_root / "planning" / "milestones" / "sprints" / "user-stories" / "tasks").mkdir(
            parents=True
        )
        (self.repo_root / "planning" / "ado_config.md").write_text(CONFIG_TEXT, encoding="utf-8")
        (self.repo_root / ".env").write_text("ADO_PAT=test-pat\n", encoding="utf-8")
        self.story_path = (
            self.repo_root / "planning" / "milestones" / "sprints" / "user-stories" / "U1.1.1-story.md"
        )
        self.task_path = (
            self.repo_root
            / "planning"
            / "milestones"
            / "sprints"
            / "user-stories"
            / "tasks"
            / "T1.1.1.1-task.md"
        )
        self.story_path.write_text(STORY_TEXT, encoding="utf-8")
        self.task_path.write_text(TASK_TEXT, encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.repo_root, ignore_errors=True)

    def load_config(self) -> object:
        return ado_update.AdoConfig.load(self.repo_root / "planning" / "ado_config.md")

    def test_load_planning_items_and_metadata(self) -> None:
        config = self.load_config()
        items = ado_update.load_items(self.repo_root, config)
        self.assertEqual(2, len(items))
        story = next(item for item in items if item.repo_key == "U1.1.1")
        self.assertEqual("User Story", story.work_item_type)
        self.assertEqual(
            ["Story metadata is parsed.", "Acceptance criteria reach ADO."],
            story.acceptance_criteria,
        )

    def test_split_frontmatter_supports_crlf(self) -> None:
        crlf_path = self.repo_root / "planning" / "milestones" / "sprints" / "user-stories" / "U2-story.md"
        crlf_path.write_bytes(
            b"---\r\nrepo_key: U2\r\ntitle: Windows Story\r\nstatus: planned\r\nowner: Taylor Owner\r\n"
            b"ado_sync: enabled\r\nado_work_item_type: User Story\r\nado_area_path: ExampleProject\r\n"
            b"ado_iteration_path: ExampleProject\\2026.12\r\n---\r\n# Story Plan: U2 Windows Story\r\n"
            b"\r\n## Acceptance Criteria\r\n\r\n- [ ] Works on CRLF\r\n"
        )
        item = ado_update.load_planning_item(crlf_path)
        self.assertEqual("U2", item.repo_key)
        self.assertEqual(["Works on CRLF"], item.acceptance_criteria)

    def test_seed_from_xlsx_updates_frontmatter(self) -> None:
        stories_path = self.repo_root / "us.xlsx"
        tasks_path = self.repo_root / "tsk.xlsx"
        self.write_story_workbook(stories_path)
        self.write_task_workbook(tasks_path)
        config = self.load_config()
        items = ado_update.load_items(self.repo_root, config)
        args = type("Args", (), {"user_stories": str(stories_path), "tasks": str(tasks_path)})()
        exit_code = ado_update.run_seed_from_xlsx(args, self.repo_root, config, items)
        self.assertEqual(0, exit_code)
        seeded_story = ado_update.load_planning_item(self.story_path)
        seeded_task = ado_update.load_planning_item(self.task_path)
        self.assertEqual(93011, seeded_story.work_item_id)
        self.assertEqual(93303, seeded_task.work_item_id)
        self.assertEqual(93011, seeded_task.metadata["ado_parent_work_item_id"])

    def test_explicit_key_match_does_not_match_prefix_collision(self) -> None:
        item = ado_update.load_planning_item(self.task_path)
        self.assertFalse(ado_update.explicit_key_match(item, "T1.1.1.10 - Different Task"))
        self.assertTrue(ado_update.explicit_key_match(item, "T1.1.1.1 - Add CLI Commands"))

    def test_build_patch_document_includes_acceptance_and_state(self) -> None:
        config = self.load_config()
        story = ado_update.load_planning_item(self.story_path)
        existing = {
            "id": 93011,
            "rev": 7,
            "fields": {"System.Title": "Old Title", "System.State": "New"},
            "relations": [],
        }
        patch, desired_fields, desired_hash = ado_update.build_patch_document(story, config, existing)
        field_paths = {entry["path"] for entry in patch if entry["path"].startswith("/fields/")}
        self.assertIn("/fields/System.Title", field_paths)
        self.assertIn("/fields/Microsoft.VSTS.Common.AcceptanceCriteria", field_paths)
        self.assertEqual("New", desired_fields["System.State"])
        self.assertTrue(desired_hash)

    def test_conflict_detection_includes_remote_parent_drift(self) -> None:
        config = self.load_config()
        task = ado_update.load_planning_item(self.task_path)
        task.metadata["ado_last_synced_revision"] = 4
        desired_fields, parent_id = ado_update.build_desired_fields(task, config)
        desired_hash = ado_update.compute_desired_hash(desired_fields, parent_id)
        task.metadata["ado_last_synced_hash"] = desired_hash
        existing = {
            "id": 93303,
            "rev": 5,
            "fields": desired_fields,
            "relations": [
                {
                    "rel": "System.LinkTypes.Hierarchy-Reverse",
                    "url": "https://dev.azure.com/ExampleOrg/ExampleProject/_apis/wit/workItems/99999",
                }
            ],
        }
        self.assertTrue(
            ado_update.has_conflict(task, existing, desired_fields, desired_hash, parent_id)
        )

    def test_project_onboarding_iteration_schedule_lookup(self) -> None:
        onboarding_path = self.repo_root / "planning" / "project_onboarding.md"
        onboarding_path.write_text(
            """---
code_reference_system: github
repo_url: https://example.com/org/repo
project_owner: owner@example.com
ado_project: ExampleProject
ado_team: Example Team
starting_iteration: ExampleProject\\2026.12
iteration_schedule:
  - iteration_path: ExampleProject\\2026.12
    start_date: 2026-06-08
    end_date: 2026-06-19
  - iteration_path: ExampleProject\\2026.13
    start_date: 2026-06-22
    end_date: 2026-07-03
contributors: []
---

# Project Onboarding
""",
            encoding="utf-8",
        )
        onboarding = ado_update.load_project_onboarding(self.repo_root)
        assert onboarding is not None
        self.assertEqual("2026-06-19", onboarding.get_iteration_window("ExampleProject\\2026.12")["end_date"])
        self.assertEqual(
            "ExampleProject\\2026.13",
            onboarding.iteration_for_date(ado_update.date(2026, 6, 26))["iteration_path"],
        )

    def test_validate_reports_missing_auth_when_env_missing(self) -> None:
        (self.repo_root / ".env").write_text("", encoding="utf-8")
        config = self.load_config()
        items = ado_update.load_items(self.repo_root, config)
        exit_code, findings = ado_update.validate_items(items, config, True, self.repo_root)
        self.assertEqual(1, exit_code)
        self.assertTrue(any("ADO_PAT" in finding for finding in findings))

    def test_validate_command_does_not_require_pat(self) -> None:
        (self.repo_root / ".env").write_text("", encoding="utf-8")
        result = ado_update.execute_cli(
            ["--config", str(self.repo_root / "planning" / "ado_config.md"), "validate"],
            repo_root=self.repo_root,
        )
        self.assertEqual(0, result)

    def test_execute_cli_comment_uses_repo_key_resolution(self) -> None:
        self.seed_ids_directly()
        fake = FakeClient()
        with patch.object(ado_update, "build_client", return_value=fake):
            result = ado_update.execute_cli(
                ["--config", str(self.repo_root / "planning" / "ado_config.md"), "comment", "--repo-key", "U1.1.1", "--text", "Mirror note"],
                repo_root=self.repo_root,
            )
        self.assertEqual(0, result)
        self.assertEqual([(93011, "Mirror note")], fake.comments)

    def test_execute_cli_pr_transition_updates_state(self) -> None:
        self.seed_ids_directly()
        fake = FakeClient()
        with patch.object(ado_update, "build_client", return_value=fake):
            result = ado_update.execute_cli(
                ["--config", str(self.repo_root / "planning" / "ado_config.md"), "pr-transition", "--repo-key", "T1.1.1.1", "--event", "merged"],
                repo_root=self.repo_root,
            )
        self.assertEqual(0, result)
        updated_task = ado_update.load_planning_item(self.task_path)
        self.assertEqual("done", updated_task.status)
        self.assertEqual(1, len(fake.updated))
        patch_payload = fake.updated[0][1]
        self.assertTrue(any(entry.get("value") == "Closed" for entry in patch_payload))

    def test_execute_cli_plan_writes_audit_report(self) -> None:
        self.seed_ids_directly()
        fake = FakeClient()
        with patch.object(ado_update, "build_client", return_value=fake):
            result = ado_update.execute_cli(
                ["--config", str(self.repo_root / "planning" / "ado_config.md"), "plan"],
                repo_root=self.repo_root,
            )
        self.assertEqual(0, result)
        audit_files = list((self.repo_root / "planning" / "ado-sync").glob("*-dry-run.json"))
        self.assertEqual(1, len(audit_files))
        report = json.loads(audit_files[0].read_text(encoding="utf-8"))
        self.assertEqual("dry-run", report["mode"])

    def seed_ids_directly(self) -> None:
        story = ado_update.load_planning_item(self.story_path)
        story.metadata["ado_work_item_id"] = 93011
        story.metadata["ado_last_synced_revision"] = 7
        story.metadata["ado_last_synced_hash"] = "seed"
        story.write()
        task = ado_update.load_planning_item(self.task_path)
        task.metadata["ado_work_item_id"] = 93303
        task.metadata["ado_parent_work_item_id"] = 93011
        task.metadata["ado_last_synced_revision"] = 4
        task.metadata["ado_last_synced_hash"] = "seed"
        task.write()

    def write_story_workbook(self, path: Path) -> None:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Work items"
        sheet.append(
            [
                "Id",
                "Work Item Type",
                "Title",
                "Assigned To",
                "State",
                "Area ID",
                "Iteration ID",
                "Description",
                "Acceptance Criteria",
                "Project Owner",
                "Story Points",
                "Story Points 2",
                "Start Date",
                "Due Date",
                "Parent ID",
                "Parent Title",
                "Parent Work Item Type",
                "QA",
                "Link",
            ]
        )
        sheet.append(
            [
                93011,
                "User Story",
                "U1.1.1 - Align Story Metadata",
                "Taylor Owner",
                "New",
                2017,
                1995,
                "<div>desc</div>",
                "<ul><li>a</li></ul>",
                None,
                3,
                None,
                None,
                None,
                None,
                None,
                None,
                None,
                "[Open in Azure DevOps]",
            ]
        )
        workbook.save(path)

    def write_task_workbook(self, path: Path) -> None:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Work items"
        sheet.append(
            [
                "Id",
                "Work Item Type",
                "Title",
                "Assigned To",
                "State",
                "Original Estimate",
                "Remaining Work",
                "Completed Work",
                "Area ID",
                "Iteration ID",
                "Parent Title",
                "Parent ID",
                "Parent Work Item Type",
            ]
        )
        sheet.append(
            [
                93303,
                "Task",
                "T1.1.1.1 - Add CLI Commands",
                "Taylor Owner",
                "New",
                4,
                4,
                0,
                2017,
                1995,
                "U1.1.1 - Align Story Metadata",
                93011,
                "User Story",
            ]
        )
        workbook.save(path)


if __name__ == "__main__":
    unittest.main()
