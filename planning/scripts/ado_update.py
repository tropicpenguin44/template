"""
Repository-first Azure DevOps sync for story and task planning artifacts.

This script treats markdown planning files as the source of truth and mirrors
selected fields into Azure DevOps work items.
"""

from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import UTC, date, datetime
from html import escape
from pathlib import Path
from typing import Any, Iterable, Sequence
from urllib import error, parse, request

import yaml
from openpyxl import load_workbook


REPO_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = REPO_ROOT / "planning" / "ado_config.md"
PROJECT_ONBOARDING_PATH = REPO_ROOT / "planning" / "project_onboarding.md"
DOCS_REQUIRED = (
    REPO_ROOT / ".shared" / "standards" / "ado-mirror-workflow.md",
    CONFIG_PATH,
)
TRACKED_REMOTE_FIELDS = (
    "System.Title",
    "System.Description",
    "Microsoft.VSTS.Common.AcceptanceCriteria",
    "System.State",
    "System.AssignedTo",
    "System.AreaPath",
    "System.IterationPath",
    "System.Tags",
    "Microsoft.VSTS.Scheduling.StoryPoints",
    "Microsoft.VSTS.Scheduling.StartDate",
    "Microsoft.VSTS.Scheduling.FinishDate",
    "Microsoft.VSTS.Scheduling.TargetDate",
    "Microsoft.VSTS.Scheduling.DueDate",
    "Microsoft.VSTS.Scheduling.OriginalEstimate",
    "Microsoft.VSTS.Scheduling.RemainingWork",
    "Microsoft.VSTS.Scheduling.CompletedWork",
)
AUTOMATION_FIELDS = (
    "ado_work_item_id",
    "ado_work_item_url",
    "ado_last_synced_at",
    "ado_last_synced_revision",
    "ado_last_synced_hash",
    "ado_sync_status",
    "ado_area_id",
    "ado_iteration_id",
)
METADATA_ORDER = (
    "repo_key",
    "ado_display_key",
    "title",
    "status",
    "owner",
    "ado_sync",
    "ado_work_item_type",
    "ado_area_path",
    "ado_iteration_path",
    "ado_parent_key",
    "project_code",
    "parent_project_id",
    "ado_tags",
    "start_date",
    "due_date",
    "story_points",
    "original_estimate_hours",
    "remaining_work_hours",
    "completed_work_hours",
    "ado_work_item_id",
    "ado_work_item_url",
    "ado_last_synced_at",
    "ado_last_synced_revision",
    "ado_last_synced_hash",
    "ado_sync_status",
    "ado_area_id",
    "ado_iteration_id",
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
TITLE_KEY_PREFIX_RE = re.compile(r"^[A-Z]{1,6}-\d+(?:\.\d+)*\s*[-:]\s*")


class AdoSyncError(RuntimeError):
    """Base error for ADO sync failures."""


def utc_now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_scalar(value: Any) -> Any:
    if isinstance(value, str):
        stripped = value.strip()
        if stripped == "":
            return None
        return stripped
    return value


def strip_matching_quotes(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def load_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = strip_matching_quotes(value.strip())
    return values


def split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}, text
    marker = "\n---\n"
    end = normalized.find(marker, 4)
    if end == -1:
        return {}, text
    raw_frontmatter = normalized[4:end]
    body = normalized[end + len(marker) :]
    metadata = yaml.safe_load(raw_frontmatter) or {}
    if not isinstance(metadata, dict):
        raise AdoSyncError("Frontmatter must parse to a mapping.")
    return metadata, body


def serialize_frontmatter(metadata: dict[str, Any], body: str) -> str:
    ordered: dict[str, Any] = {}
    for key in METADATA_ORDER:
        if key in metadata and metadata[key] is not None:
            ordered[key] = metadata[key]
    for key in sorted(metadata):
        if key not in ordered and metadata[key] is not None:
            ordered[key] = metadata[key]
    dumped = yaml.safe_dump(ordered, sort_keys=False, allow_unicode=False).strip()
    if not body.startswith("\n"):
        body = "\n" + body
    return f"---\n{dumped}\n---{body}"


def parse_markdown_sections(body: str) -> tuple[str | None, dict[str, str]]:
    title: str | None = None
    sections: dict[str, list[str]] = {}
    current_section: str | None = None
    for line in body.splitlines():
        heading_match = HEADING_RE.match(line.strip())
        if heading_match:
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            if level == 1 and title is None:
                title = heading_text
                current_section = None
                continue
            if level == 2:
                current_section = heading_text
                sections.setdefault(current_section, [])
                continue
        if current_section is not None:
            sections[current_section].append(line)
    normalized = {name: "\n".join(lines).strip() for name, lines in sections.items()}
    return title, normalized


def normalize_title(value: str | None) -> str:
    if value is None:
        return ""
    collapsed = TITLE_KEY_PREFIX_RE.sub("", value.strip())
    return re.sub(r"\s+", " ", collapsed).strip().lower()


def repo_key_to_ado_display_key(repo_key: str | None) -> str | None:
    if not repo_key:
        return None
    story_match = re.fullmatch(r"U(\d+)\.(\d+)\.(\d+)", repo_key)
    if story_match:
        _, sprint_id, story_id = story_match.groups()
        return f"US-{sprint_id}.{story_id}"
    task_match = re.fullmatch(r"T(\d+)\.(\d+)\.(\d+)\.(\d+)", repo_key)
    if task_match:
        _, sprint_id, story_id, task_id = task_match.groups()
        return f"TK-{sprint_id}.{story_id}.{task_id}"
    return repo_key


def markdown_text_to_html(text: str) -> str:
    paragraphs: list[str] = []
    bullets: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            if bullets:
                bullet_html = "".join(f"<li>{escape(item)}</li>" for item in bullets)
                paragraphs.append(f"<ul>{bullet_html}</ul>")
                bullets = []
            continue
        bullet_match = re.match(r"^[-*]\s+(?:\[[ xX]\]\s+)?(.*)$", line)
        if bullet_match:
            bullets.append(bullet_match.group(1).strip())
            continue
        if bullets:
            bullet_html = "".join(f"<li>{escape(item)}</li>" for item in bullets)
            paragraphs.append(f"<ul>{bullet_html}</ul>")
            bullets = []
        paragraphs.append(f"<p>{escape(line)}</p>")
    if bullets:
        bullet_html = "".join(f"<li>{escape(item)}</li>" for item in bullets)
        paragraphs.append(f"<ul>{bullet_html}</ul>")
    return "".join(paragraphs)


def bullet_text_items(text: str) -> list[str]:
    items: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        match = re.match(r"^[-*]\s+(?:\[[ xX]\]\s+)?(.*)$", line)
        if match:
            value = match.group(1).strip()
            if value:
                items.append(value)
    return items


def strip_label_prefix(text: str) -> str:
    if ":" not in text:
        return text.strip()
    _, remainder = text.split(":", 1)
    return remainder.strip()


def ensure_sentence(text: str) -> str:
    normalized = text.strip()
    if not normalized:
        return normalized
    if normalized[-1] not in ".!?":
        return f"{normalized}."
    return normalized


def extract_acceptance_criteria(section_text: str) -> list[str]:
    criteria: list[str] = []
    for raw_line in section_text.splitlines():
        line = raw_line.strip()
        match = re.match(r"^[-*]\s+(?:\[[ xX]\]\s+)?(.*)$", line)
        if match:
            value = match.group(1).strip()
            if value:
                criteria.append(value)
    return criteria


def normalize_tags(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str):
        parts = re.split(r"[;,]", value)
        return [part.strip() for part in parts if part.strip()]
    return [str(value).strip()]


def normalize_identity(value: Any) -> str | None:
    if isinstance(value, dict):
        return parse_scalar(value.get("displayName") or value.get("uniqueName"))
    return parse_scalar(value)


def normalize_field_value(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, dict):
        if "displayName" in value or "uniqueName" in value:
            return normalize_identity(value)
        normalized_dict = {str(key): normalize_field_value(val) for key, val in value.items()}
        return normalized_dict
    if isinstance(value, list):
        return [normalize_field_value(item) for item in value]
    if isinstance(value, str):
        return value.strip()
    return value


def create_work_item_url(config: "AdoConfig", work_item_id: int) -> str:
    return f"{config.base_url}/_workitems/edit/{work_item_id}"


def coerce_revision(value: Any) -> int | None:
    if value in (None, ""):
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


@dataclass
class AdoConfig:
    organization: str
    project: str
    default_team: str
    base_url: str
    default_area_path: str
    default_iteration_path: str | None
    default_project_code: str | None
    default_parent_project_id: int | None
    iteration_path_strategy: str
    sync_roots: list[str]
    audit_dir: str | None
    auth_env_var: str
    state_map: dict[str, str]
    pr_transition_map: dict[str, str | None]

    @classmethod
    def load(cls, path: Path) -> "AdoConfig":
        metadata, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if not metadata:
            raise AdoSyncError(f"{path} is missing YAML frontmatter.")
        organization = parse_scalar(metadata.get("organization"))
        project = parse_scalar(metadata.get("project"))
        default_team = parse_scalar(metadata.get("default_team")) or ""
        if not organization or not project:
            raise AdoSyncError("ADO config requires organization and project.")
        base_url = parse_scalar(metadata.get("base_url")) or f"https://dev.azure.com/{organization}/{project}"
        default_area_path = parse_scalar(metadata.get("default_area_path")) or project
        default_iteration_path = parse_scalar(metadata.get("default_iteration_path"))
        default_project_code = parse_scalar(metadata.get("default_project_code"))
        default_parent_project_id_raw = parse_scalar(metadata.get("default_parent_project_id"))
        default_parent_project_id = (
            int(default_parent_project_id_raw) if default_parent_project_id_raw not in (None, "") else None
        )
        iteration_path_strategy = parse_scalar(metadata.get("iteration_path_strategy")) or "explicit_only"
        sync_roots = metadata.get("sync_roots") or [
            "planning/milestones/sprints/user-stories/**/*.md",
            "planning/milestones/sprints/user-stories/tasks/**/*.md",
        ]
        audit_dir = parse_scalar(metadata.get("audit_dir"))
        auth_env_var = parse_scalar(metadata.get("auth_env_var")) or "ADO_PAT"
        state_map = metadata.get("state_map") or {}
        pr_transition_map = metadata.get("pr_transition_map") or {}
        return cls(
            organization=organization,
            project=project,
            default_team=default_team,
            base_url=base_url,
            default_area_path=default_area_path,
            default_iteration_path=default_iteration_path,
            default_project_code=default_project_code,
            default_parent_project_id=default_parent_project_id,
            iteration_path_strategy=iteration_path_strategy,
            sync_roots=list(sync_roots),
            audit_dir=audit_dir,
            auth_env_var=auth_env_var,
            state_map={str(key): str(value) for key, value in state_map.items()},
            pr_transition_map={
                str(key): (None if value is None else str(value))
                for key, value in pr_transition_map.items()
            },
        )

@dataclass
class ProjectOnboarding:
    code_reference_system: str
    repo_url: str | None
    project_owner: str | None
    ado_project: str | None
    ado_team: str | None
    starting_iteration: str | None
    iteration_schedule: list[dict[str, str]]
    contributors: list[dict[str, Any]]

    @classmethod
    def load(cls, path: Path) -> "ProjectOnboarding":
        metadata, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if not metadata:
            raise AdoSyncError(f"{path} is missing YAML frontmatter.")
        return cls(
            code_reference_system=(parse_scalar(metadata.get("code_reference_system")) or "github").lower(),
            repo_url=parse_scalar(metadata.get("repo_url")),
            project_owner=parse_scalar(metadata.get("project_owner")),
            ado_project=parse_scalar(metadata.get("ado_project")),
            ado_team=parse_scalar(metadata.get("ado_team")),
            starting_iteration=parse_scalar(metadata.get("starting_iteration")),
            iteration_schedule=cls._normalize_iteration_schedule(metadata.get("iteration_schedule")),
            contributors=list(metadata.get("contributors") or []),
        )

    @staticmethod
    def _normalize_iteration_schedule(value: Any) -> list[dict[str, str]]:
        normalized: list[dict[str, str]] = []
        if not isinstance(value, list):
            return normalized
        for raw_entry in value:
            if not isinstance(raw_entry, dict):
                continue
            iteration_path = parse_scalar(raw_entry.get("iteration_path"))
            start_date_value = normalize_field_value(raw_entry.get("start_date"))
            end_date_value = normalize_field_value(raw_entry.get("end_date"))
            start_date = parse_scalar(start_date_value)
            end_date = parse_scalar(end_date_value)
            if not iteration_path or not start_date or not end_date:
                continue
            normalized.append(
                {
                    "iteration_path": iteration_path,
                    "start_date": start_date,
                    "end_date": end_date,
                }
            )
        return normalized

    def get_iteration_window(self, iteration_path: str) -> dict[str, str] | None:
        for entry in self.iteration_schedule:
            if entry["iteration_path"] == iteration_path:
                return entry
        return None

    def iteration_for_date(self, target_date: date) -> dict[str, str] | None:
        for entry in self.iteration_schedule:
            try:
                start_date = date.fromisoformat(entry["start_date"])
                end_date = date.fromisoformat(entry["end_date"])
            except ValueError:
                continue
            if start_date <= target_date <= end_date:
                return entry
        return None

    def build_commit_url(self, commit_sha: str) -> str | None:
        if not self.repo_url:
            return None
        base = self.repo_url.rstrip("/")
        return f"{base}/commit/{commit_sha}"

    def build_pr_url(self, pr_number: str) -> str | None:
        if not self.repo_url:
            return None
        base = self.repo_url.rstrip("/")
        if self.code_reference_system == "github":
            return f"{base}/pull/{pr_number}"
        if self.code_reference_system == "ado":
            return f"{base}/pullrequest/{pr_number}"
        return None


@dataclass
class PlanningItem:
    path: Path
    metadata: dict[str, Any]
    body: str
    sections: dict[str, str]
    heading_title: str | None

    @property
    def repo_key(self) -> str | None:
        return parse_scalar(self.metadata.get("repo_key"))

    @property
    def title(self) -> str | None:
        return parse_scalar(self.metadata.get("title"))

    @property
    def ado_display_key(self) -> str | None:
        configured = parse_scalar(self.metadata.get("ado_display_key"))
        if configured:
            return configured
        return repo_key_to_ado_display_key(self.repo_key)

    @property
    def status(self) -> str | None:
        return parse_scalar(self.metadata.get("status"))

    @property
    def owner(self) -> str | None:
        return parse_scalar(self.metadata.get("owner"))

    @property
    def work_item_type(self) -> str | None:
        return parse_scalar(self.metadata.get("ado_work_item_type"))

    @property
    def sync_enabled(self) -> bool:
        value = parse_scalar(self.metadata.get("ado_sync"))
        return value == "enabled"

    @property
    def work_item_id(self) -> int | None:
        value = self.metadata.get("ado_work_item_id")
        if value in (None, ""):
            return None
        return int(value)

    @property
    def last_synced_revision(self) -> int | None:
        return coerce_revision(self.metadata.get("ado_last_synced_revision"))

    @property
    def last_synced_hash(self) -> str | None:
        return parse_scalar(self.metadata.get("ado_last_synced_hash"))

    @property
    def parent_key(self) -> str | None:
        return parse_scalar(self.metadata.get("ado_parent_key"))

    @property
    def acceptance_criteria(self) -> list[str]:
        return extract_acceptance_criteria(self.sections.get("Acceptance Criteria", ""))

    def description_html(self) -> str:
        if self.work_item_type == "User Story":
            outcome_items = {
                item.split(":", 1)[0].strip().lower(): strip_label_prefix(item)
                for item in bullet_text_items(self.sections.get("Outcome", ""))
                if ":" in item
            }
            scope_items = {
                item.split(":", 1)[0].strip().lower(): strip_label_prefix(item)
                for item in bullet_text_items(self.sections.get("Scope", ""))
                if ":" in item
            }
            paragraph_one_parts = [
                outcome_items.get("user story"),
                outcome_items.get("desired result"),
            ]
            paragraph_two_parts = []
            if scope_items.get("in scope"):
                paragraph_two_parts.append(f"In scope, {scope_items['in scope'][0].lower()}{scope_items['in scope'][1:]}" if len(scope_items["in scope"]) > 1 else scope_items["in scope"])
            if scope_items.get("touched areas"):
                paragraph_two_parts.append(f"It touches {scope_items['touched areas']}.")
            if outcome_items.get("non-goals"):
                non_goals = outcome_items["non-goals"].strip()
                if non_goals.lower().startswith(("it does not", "this does not")):
                    paragraph_two_parts.append(non_goals)
                elif len(non_goals) > 1:
                    paragraph_two_parts.append(f"It does not cover {non_goals[0].lower()}{non_goals[1:]}")
                else:
                    paragraph_two_parts.append(non_goals)
            paragraphs = []
            first_paragraph = " ".join(ensure_sentence(part) for part in paragraph_one_parts if part)
            second_paragraph = " ".join(ensure_sentence(part) for part in paragraph_two_parts if part)
            if first_paragraph:
                paragraphs.append(f"<p>{escape(first_paragraph)}</p>")
            if second_paragraph:
                paragraphs.append(f"<p>{escape(second_paragraph)}</p>")
            if paragraphs:
                return "".join(paragraphs)
            fragments = [self.sections[name] for name in ("Outcome", "Scope") if self.sections.get(name)]
        elif self.work_item_type == "Task":
            fragments = [
                self.sections[name]
                for name in ("Goal", "Scope", "Implementation Notes")
                if self.sections.get(name)
            ]
        else:
            fragments = [self.sections[name] for name in self.sections if self.sections.get(name)]
        if not fragments and self.body.strip():
            fragments = [self.body.strip()]
        return markdown_text_to_html("\n\n".join(fragments))

    def metadata_errors(self) -> list[str]:
        errors: list[str] = []
        required = (
            "repo_key",
            "title",
            "status",
            "owner",
            "ado_sync",
            "ado_work_item_type",
            "ado_area_path",
            "ado_iteration_path",
        )
        for key in required:
            if parse_scalar(self.metadata.get(key)) is None:
                errors.append(f"missing {key}")
        if self.work_item_type == "Task" and parse_scalar(self.metadata.get("ado_parent_key")) is None:
            errors.append("missing ado_parent_key")
        if self.work_item_type == "User Story" and not self.acceptance_criteria:
            errors.append("missing acceptance criteria bullets")
        return errors

    def write(self) -> None:
        rendered = serialize_frontmatter(self.metadata, self.body)
        self.path.write_text(rendered, encoding="utf-8")

    def clone_metadata(self) -> dict[str, Any]:
        return copy.deepcopy(self.metadata)


def load_planning_item(path: Path) -> PlanningItem:
    text = path.read_text(encoding="utf-8")
    metadata, body = split_frontmatter(text)
    heading_title, sections = parse_markdown_sections(body)
    if "title" not in metadata and heading_title:
        metadata["title"] = heading_title
    if "repo_key" not in metadata and heading_title and ":" in heading_title:
        prefix = heading_title.split(":", 1)[0].strip()
        key_candidate = prefix.split()[-1]
        metadata["repo_key"] = key_candidate
    return PlanningItem(
        path=path,
        metadata=metadata,
        body=body,
        sections=sections,
        heading_title=heading_title,
    )


def load_items(repo_root: Path, config: AdoConfig) -> list[PlanningItem]:
    discovered: dict[Path, PlanningItem] = {}
    for pattern in config.sync_roots:
        for path in repo_root.glob(pattern):
            if path.is_file():
                discovered[path.resolve()] = load_planning_item(path.resolve())
    return sorted(discovered.values(), key=lambda item: str(item.path))


def load_project_onboarding(repo_root: Path) -> ProjectOnboarding | None:
    onboarding_path = repo_root / "planning" / "project_onboarding.md"
    if not onboarding_path.exists():
        return None
    return ProjectOnboarding.load(onboarding_path)


def index_items(items: Iterable[PlanningItem]) -> dict[str, PlanningItem]:
    keyed: dict[str, PlanningItem] = {}
    for item in items:
        if item.repo_key:
            keyed[item.repo_key] = item
    return keyed


def build_desired_fields(
    item: PlanningItem,
    config: AdoConfig,
    items_by_key: dict[str, PlanningItem] | None = None,
) -> tuple[dict[str, Any], int | None]:
    items_by_key = items_by_key or {}
    area_path = parse_scalar(item.metadata.get("ado_area_path")) or config.default_area_path
    iteration_path = parse_scalar(item.metadata.get("ado_iteration_path")) or config.default_iteration_path
    ado_title = item.title
    if item.ado_display_key and item.title:
        ado_title = f"{item.ado_display_key} - {item.title}"
    fields: dict[str, Any] = {
        "System.Title": ado_title,
        "System.Description": item.description_html(),
        "System.State": config.state_map.get(item.status or "", item.status),
        "System.AreaPath": area_path,
        "System.IterationPath": iteration_path,
    }
    if item.owner:
        fields["System.AssignedTo"] = item.owner
    tags = normalize_tags(item.metadata.get("ado_tags"))
    if tags:
        fields["System.Tags"] = "; ".join(tags)
    if item.work_item_type == "User Story":
        if item.acceptance_criteria:
            fields["Microsoft.VSTS.Common.AcceptanceCriteria"] = markdown_text_to_html(
                "\n".join(f"- {criterion}" for criterion in item.acceptance_criteria)
            )
        story_points = item.metadata.get("story_points")
        if story_points not in (None, ""):
            fields["Microsoft.VSTS.Scheduling.StoryPoints"] = float(story_points)
            fields["Custom.StoryPoints2"] = float(story_points)
        project_code = parse_scalar(item.metadata.get("project_code")) or config.default_project_code
        if project_code:
            fields["Custom.ProjectCode"] = str(project_code)
    if item.work_item_type == "Task":
        original_estimate = item.metadata.get("original_estimate_hours")
        remaining_work = item.metadata.get("remaining_work_hours")
        completed_work = item.metadata.get("completed_work_hours")
        if original_estimate not in (None, ""):
            fields["Microsoft.VSTS.Scheduling.OriginalEstimate"] = float(original_estimate)
        if remaining_work not in (None, ""):
            fields["Microsoft.VSTS.Scheduling.RemainingWork"] = float(remaining_work)
        if completed_work not in (None, ""):
            fields["Microsoft.VSTS.Scheduling.CompletedWork"] = float(completed_work)
    start_date = parse_scalar(item.metadata.get("start_date"))
    due_date = parse_scalar(item.metadata.get("due_date"))
    if start_date:
        fields["Microsoft.VSTS.Scheduling.StartDate"] = normalize_field_value(start_date)
    if due_date:
        fields["Microsoft.VSTS.Scheduling.FinishDate"] = normalize_field_value(due_date)
        fields["Microsoft.VSTS.Scheduling.TargetDate"] = normalize_field_value(due_date)
        fields["Microsoft.VSTS.Scheduling.DueDate"] = normalize_field_value(due_date)
    parent_id = None
    parent_work_item_id = item.metadata.get("ado_parent_work_item_id")
    if parent_work_item_id not in (None, ""):
        parent_id = int(parent_work_item_id)
    elif item.parent_key:
        parent_item = items_by_key.get(item.parent_key)
        if parent_item and parent_item.work_item_id is not None:
            parent_id = parent_item.work_item_id
    elif item.work_item_type == "User Story":
        parent_project_id = parse_scalar(item.metadata.get("parent_project_id"))
        if parent_project_id not in (None, ""):
            parent_id = int(parent_project_id)
        elif config.default_parent_project_id is not None:
            parent_id = config.default_parent_project_id
    return fields, parent_id


def build_state_only_patch(item: PlanningItem, config: AdoConfig, revision: int | None) -> list[dict[str, Any]]:
    patch: list[dict[str, Any]] = []
    if revision is not None:
        patch.append({"op": "test", "path": "/rev", "value": revision})
    remote_state = config.state_map.get(item.status or "", item.status)
    patch.append({"op": "add", "path": "/fields/System.State", "value": remote_state})
    return patch


def relation_exists(existing: dict[str, Any], parent_id: int) -> bool:
    for relation in existing.get("relations", []) or []:
        if relation.get("rel") != "System.LinkTypes.Hierarchy-Reverse":
            continue
        if relation.get("url", "").endswith(f"/workItems/{parent_id}"):
            return True
    return False


def extract_remote_parent_id(existing: dict[str, Any]) -> int | None:
    for relation in existing.get("relations", []) or []:
        if relation.get("rel") != "System.LinkTypes.Hierarchy-Reverse":
            continue
        url = str(relation.get("url") or "")
        match = re.search(r"/workItems/(\d+)$", url)
        if match:
            return int(match.group(1))
    return None


def build_patch_document(
    item: PlanningItem,
    config: AdoConfig,
    items_by_key: dict[str, PlanningItem],
    existing: dict[str, Any] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any], str]:
    desired_fields, parent_id = build_desired_fields(item, config, items_by_key)
    desired_hash = compute_desired_hash(desired_fields, parent_id)
    patch: list[dict[str, Any]] = []
    if existing is not None:
        patch.append({"op": "test", "path": "/rev", "value": existing["rev"]})
    existing_fields = existing.get("fields", {}) if existing else {}
    for field_name, desired_value in desired_fields.items():
        if desired_value is None:
            continue
        if normalize_field_value(existing_fields.get(field_name)) == normalize_field_value(desired_value):
            continue
        patch.append({"op": "add", "path": f"/fields/{field_name}", "value": desired_value})
    if parent_id is not None and (existing is None or not relation_exists(existing, parent_id)):
        patch.append(
            {
                "op": "add",
                "path": "/relations/-",
                "value": {
                    "rel": "System.LinkTypes.Hierarchy-Reverse",
                    "url": f"{config.base_url}/_apis/wit/workItems/{parent_id}",
                },
            }
        )
    return patch, desired_fields, desired_hash


def compute_desired_hash(desired_fields: dict[str, Any], parent_id: int | None) -> str:
    payload = {
        "fields": {key: normalize_field_value(value) for key, value in sorted(desired_fields.items())},
        "parent_id": parent_id,
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha1(encoded.encode("utf-8")).hexdigest()


def compute_remote_hash(existing: dict[str, Any], parent_id: int | None) -> str:
    fields = existing.get("fields", {})
    snapshot = {field: normalize_field_value(fields.get(field)) for field in TRACKED_REMOTE_FIELDS}
    payload = {"fields": snapshot, "parent_id": extract_remote_parent_id(existing)}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha1(encoded.encode("utf-8")).hexdigest()


def has_conflict(
    item: PlanningItem,
    existing: dict[str, Any],
    desired_fields: dict[str, Any],
    desired_hash: str,
    parent_id: int | None,
) -> bool:
    last_revision = item.last_synced_revision
    if last_revision is None or existing.get("rev") == last_revision:
        return False
    last_hash = item.last_synced_hash
    if last_hash:
        repo_changed = desired_hash != last_hash
        remote_changed = compute_remote_hash(existing, parent_id) != last_hash
        remote_parent_id = extract_remote_parent_id(existing)
        if remote_parent_id != parent_id:
            return True
        return repo_changed and remote_changed
    existing_fields = existing.get("fields", {})
    for field_name in TRACKED_REMOTE_FIELDS:
        if normalize_field_value(existing_fields.get(field_name)) != normalize_field_value(
            desired_fields.get(field_name)
        ):
            return True
    return False


def format_commit_comment(
    item: PlanningItem,
    commit_number: str,
    commit_sha: str,
    summary: str,
    commit_url: str | None,
) -> str:
    display_key = item.ado_display_key or item.repo_key or "item"
    short_sha = commit_sha[:7]
    commit_ref = f"[commit {commit_number} ({short_sha})]({commit_url})" if commit_url else f"commit {commit_number} ({short_sha})"
    clean_summary = summary.strip()
    if clean_summary and clean_summary[-1] not in ".!?":
        clean_summary = f"{clean_summary}."
    return (
        f"{commit_ref} is recorded for {display_key}. "
        f"{clean_summary}"
    )


def format_pr_comment(
    item: PlanningItem,
    pr_number: str,
    pr_url: str | None,
    deliverable: str,
    implementation: str,
    verification: str,
    accepted: list[str],
) -> str:
    display_key = item.ado_display_key or item.repo_key or "item"
    pr_ref = f"[PR #{pr_number}]({pr_url})" if pr_url else f"PR #{pr_number}"
    paragraph_one = (
        f"{pr_ref} is ready for review for {display_key}. "
        f"{deliverable.strip()}"
    )
    paragraph_two = (
        f"{implementation.strip()} "
        f"This PR is intended to deliver the scoped story outcome without expanding beyond the planned work."
    )
    paragraph_three = (
        f"{verification.strip()} "
        f"The passed acceptance criteria are listed below."
    )
    checklist = "\n".join(f"- [x] {criterion.strip()}" for criterion in accepted if criterion.strip())
    return f"{paragraph_one}\n\n{paragraph_two}\n\n{paragraph_three}\n\n{checklist}"


class AdoClient:
    def __init__(self, config: AdoConfig, pat: str) -> None:
        self.config = config
        token = base64.b64encode(f":{pat}".encode("utf-8")).decode("ascii")
        self.default_headers = {
            "Authorization": f"Basic {token}",
            "Accept": "application/json",
            "X-TFS-FedAuthRedirect": "Suppress",
        }

    def _request(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        url = f"{self.config.base_url}{path}"
        if query:
            query_string = parse.urlencode(
                {key: value for key, value in query.items() if value is not None},
                doseq=True,
            )
            url = f"{url}?{query_string}"
        data = None
        request_headers = dict(self.default_headers)
        if headers:
            request_headers.update(headers)
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            request_headers.setdefault("Content-Type", "application/json")
        req = request.Request(url, data=data, headers=request_headers, method=method)
        try:
            with request.urlopen(req) as response:
                payload = response.read()
                content_type = response.headers.get("Content-Type", "")
        except error.HTTPError as exc:
            details = exc.read().decode("utf-8", errors="replace")
            raise AdoSyncError(f"ADO request failed: {method} {url} -> {exc.code}: {details}") from exc
        if not payload:
            return None
        text = payload.decode("utf-8", errors="replace")
        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            snippet = text[:500].strip()
            raise AdoSyncError(
                f"ADO returned non-JSON response for {method} {url}"
                f" (content-type: {content_type or 'unknown'}): {snippet}"
            ) from exc

    def get_work_item(self, work_item_id: int) -> dict[str, Any]:
        return self._request(
            "GET",
            f"/_apis/wit/workitems/{work_item_id}",
            query={"$expand": "Relations", "api-version": "7.1"},
        )

    def create_work_item(self, work_item_type: str, patch: list[dict[str, Any]]) -> dict[str, Any]:
        return self._request(
            "POST",
            f"/_apis/wit/workitems/${parse.quote(work_item_type)}",
            query={"api-version": "7.1"},
            body=patch,
            headers={"Content-Type": "application/json-patch+json"},
        )

    def update_work_item(self, work_item_id: int, patch: list[dict[str, Any]]) -> dict[str, Any]:
        return self._request(
            "PATCH",
            f"/_apis/wit/workitems/{work_item_id}",
            query={"api-version": "7.1"},
            body=patch,
            headers={"Content-Type": "application/json-patch+json"},
        )

    def add_comment(self, work_item_id: int, text: str) -> dict[str, Any]:
        return self._request(
            "POST",
            f"/_apis/wit/workItems/{work_item_id}/comments",
            query={"format": "markdown", "api-version": "7.1-preview.4"},
            body={"text": text},
        )

    def get_classification_nodes(self, ids: Sequence[int]) -> dict[str, Any]:
        return self._request(
            "GET",
            "/_apis/wit/classificationnodes",
            query={"ids": ",".join(str(item) for item in ids), "api-version": "7.1"},
        )

    def get_team_iterations(self, timeframe: str | None = None) -> dict[str, Any]:
        return self._request(
            "GET",
            f"/{parse.quote(self.config.default_team)}/_apis/work/teamsettings/iterations",
            query={"$timeframe": timeframe, "api-version": "7.1"},
        )


def get_pat(config: AdoConfig, repo_root: Path) -> str | None:
    env = load_env_file(repo_root / ".env")
    return os.environ.get(config.auth_env_var) or env.get(config.auth_env_var)


def load_exports(stories_path: Path, tasks_path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    def read_rows(path: Path) -> list[dict[str, Any]]:
        workbook = load_workbook(path, read_only=True, data_only=True)
        worksheet = workbook[workbook.sheetnames[0]]
        iterator = worksheet.iter_rows(values_only=True)
        headers = [str(cell).strip() if cell is not None else "" for cell in next(iterator)]
        rows: list[dict[str, Any]] = []
        for raw_row in iterator:
            row = {headers[index]: raw_row[index] for index in range(len(headers))}
            rows.append(row)
        workbook.close()
        return rows

    return read_rows(stories_path), read_rows(tasks_path)


def title_candidates(item: PlanningItem) -> set[str]:
    candidates = {normalize_title(item.title)}
    if item.ado_display_key and item.title:
        candidates.add(normalize_title(f"{item.ado_display_key} - {item.title}"))
        candidates.add(normalize_title(f"{item.ado_display_key}: {item.title}"))
    if item.repo_key and item.title:
        candidates.add(normalize_title(f"{item.repo_key} - {item.title}"))
        candidates.add(normalize_title(f"{item.repo_key}: {item.title}"))
    return {value for value in candidates if value}


def explicit_key_match(item: PlanningItem, row_title: str) -> bool:
    keys = [value for value in (item.repo_key, item.ado_display_key) if value]
    for key in keys:
        escaped = re.escape(key)
        if re.search(rf"(?<![A-Za-z0-9]){escaped}(?![A-Za-z0-9])", row_title, flags=re.IGNORECASE):
            return True
    return False


def find_export_match(
    item: PlanningItem,
    story_rows: list[dict[str, Any]],
    task_rows: list[dict[str, Any]],
    items_by_key: dict[str, PlanningItem],
) -> tuple[dict[str, Any] | None, str | None]:
    pool = story_rows if item.work_item_type == "User Story" else task_rows
    type_matches = [
        row
        for row in pool
        if parse_scalar(row.get("Work Item Type")) == item.work_item_type
    ]
    key_matches = [
        row
        for row in type_matches
        if explicit_key_match(item, str(row.get("Title") or ""))
    ]
    candidates = key_matches or [
        row
        for row in type_matches
        if normalize_title(str(row.get("Title") or "")) in title_candidates(item)
    ]
    if item.work_item_type == "Task" and item.parent_key and candidates:
        parent_item = items_by_key.get(item.parent_key)
        parent_id = parent_item.work_item_id if parent_item else None
        if parent_id is not None:
            candidates = [row for row in candidates if int(row.get("Parent ID") or 0) == parent_id]
    if len(candidates) == 1:
        return candidates[0], None
    if not candidates:
        return None, "no matching export row"
    return None, "ambiguous export match"


def update_item_from_seed(item: PlanningItem, row: dict[str, Any], config: AdoConfig) -> None:
    item.metadata["ado_work_item_id"] = int(row["Id"])
    item.metadata["ado_work_item_url"] = create_work_item_url(config, int(row["Id"]))
    area_id = row.get("Area ID")
    iteration_id = row.get("Iteration ID")
    if area_id is not None:
        item.metadata["ado_area_id"] = int(area_id)
    if iteration_id is not None:
        item.metadata["ado_iteration_id"] = int(iteration_id)
    parent_id = row.get("Parent ID")
    if parent_id is not None:
        item.metadata["ado_parent_work_item_id"] = int(parent_id)
    item.metadata["ado_sync_status"] = "seeded"
    item.write()


def validate_docs_exist() -> list[str]:
    missing = [str(path.relative_to(REPO_ROOT)) for path in DOCS_REQUIRED if not path.exists()]
    return missing


def validate_items(items: list[PlanningItem], config: AdoConfig, require_auth: bool, repo_root: Path) -> tuple[int, list[str]]:
    findings: list[str] = []
    missing_docs = validate_docs_exist()
    for missing in missing_docs:
        findings.append(f"ERROR: missing required document {missing}")
    if require_auth and not get_pat(config, repo_root):
        findings.append(f"ERROR: missing {config.auth_env_var} in environment or .env")
    items_by_key = index_items(items)
    for item in items:
        if not item.sync_enabled:
            continue
        errors = item.metadata_errors()
        if item.parent_key and item.parent_key not in items_by_key:
            errors.append(f"unknown ado_parent_key {item.parent_key}")
        for issue in errors:
            findings.append(f"ERROR: {item.path.relative_to(repo_root)}: {issue}")
    return (1 if findings else 0), findings


def resolve_item(items_by_key: dict[str, PlanningItem], repo_key: str) -> PlanningItem:
    if repo_key in items_by_key:
        return items_by_key[repo_key]
    for item in items_by_key.values():
        if item.ado_display_key == repo_key:
            return item
    raise AdoSyncError(f"Unknown repo key: {repo_key}")


def build_client(config: AdoConfig, repo_root: Path) -> AdoClient:
    pat = get_pat(config, repo_root)
    if not pat:
        raise AdoSyncError(f"Missing {config.auth_env_var} in environment or .env.")
    return AdoClient(config, pat)


def sync_apply(
    items: list[PlanningItem],
    config: AdoConfig,
    repo_root: Path,
    *,
    apply_changes: bool,
    client: AdoClient | None = None,
) -> tuple[int, dict[str, Any]]:
    report = {
        "mode": "apply" if apply_changes else "dry-run",
        "timestamp": utc_now(),
        "items": [],
    }
    exit_code = 0
    if client is None:
        client = build_client(config, repo_root)
    items_by_key = index_items(items)
    for item in items:
        if not item.sync_enabled:
            continue
        entry = {
            "repo_key": item.repo_key,
            "path": str(item.path.relative_to(repo_root)),
            "action": "skip",
        }
        if item.work_item_id:
            existing = client.get_work_item(item.work_item_id)
            patch, desired_fields, desired_hash = build_patch_document(item, config, items_by_key, existing)
            _, parent_id = build_desired_fields(item, config, items_by_key)
            if has_conflict(item, existing, desired_fields, desired_hash, parent_id):
                entry["action"] = "conflict"
                entry["work_item_id"] = item.work_item_id
                item.metadata["ado_sync_status"] = "conflict"
                report["items"].append(entry)
                exit_code = 1
                continue
            if not patch or patch == [{"op": "test", "path": "/rev", "value": existing["rev"]}]:
                entry["action"] = "noop"
                entry["work_item_id"] = item.work_item_id
                report["items"].append(entry)
                continue
            entry["action"] = "update"
            entry["work_item_id"] = item.work_item_id
            entry["patch"] = patch
            if apply_changes:
                updated = client.update_work_item(item.work_item_id, patch)
                persist_sync_success(item, config, updated, desired_hash)
            report["items"].append(entry)
            continue

        patch, _, desired_hash = build_patch_document(item, config, items_by_key, None)
        entry["action"] = "create"
        entry["patch"] = patch
        if apply_changes:
            created = client.create_work_item(item.work_item_type or "Task", patch)
            persist_sync_success(item, config, created, desired_hash)
            entry["work_item_id"] = created["id"]
        report["items"].append(entry)
    return exit_code, report


def persist_sync_success(item: PlanningItem, config: AdoConfig, remote: dict[str, Any], desired_hash: str) -> None:
    item.metadata["ado_work_item_id"] = int(remote["id"])
    item.metadata["ado_work_item_url"] = create_work_item_url(config, int(remote["id"]))
    item.metadata["ado_last_synced_at"] = utc_now()
    item.metadata["ado_last_synced_revision"] = int(remote["rev"])
    item.metadata["ado_last_synced_hash"] = desired_hash
    item.metadata["ado_sync_status"] = "clean"
    item.write()


def run_seed_from_xlsx(args: argparse.Namespace, repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    stories, tasks = load_exports(Path(args.user_stories), Path(args.tasks))
    items_by_key = index_items(items)
    report = {"mode": "seed-from-xlsx", "timestamp": utc_now(), "items": []}
    exit_code = 0
    for item in items:
        if not item.sync_enabled:
            continue
        row, error_message = find_export_match(item, stories, tasks, items_by_key)
        entry = {"repo_key": item.repo_key, "path": str(item.path.relative_to(repo_root))}
        if row is None:
            entry["action"] = "unmatched"
            entry["reason"] = error_message
            report["items"].append(entry)
            exit_code = 1
            continue
        update_item_from_seed(item, row, config)
        entry["action"] = "seeded"
        entry["work_item_id"] = int(row["Id"])
        report["items"].append(entry)
    print(f"Seeded {sum(1 for item in report['items'] if item['action'] == 'seeded')} items.")
    return exit_code


def run_validate(repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    exit_code, findings = validate_items(items, config, require_auth=False, repo_root=repo_root)
    if findings:
        for finding in findings:
            print(finding)
    else:
        print("ADO mirror validation passed.")
        print(f"Scanned {len(items)} planning files.")
    return exit_code


def run_plan(repo_root: Path, config: AdoConfig, items: list[PlanningItem], apply_changes: bool) -> int:
    client = build_client(config, repo_root)
    exit_code, report = sync_apply(items, config, repo_root, apply_changes=apply_changes, client=client)
    write_audit_report(report, repo_root, config)
    created = sum(1 for item in report["items"] if item["action"] == "create")
    updated = sum(1 for item in report["items"] if item["action"] == "update")
    conflicts = sum(1 for item in report["items"] if item["action"] == "conflict")
    print(f"Summary: created={created} updated={updated} conflicts={conflicts}")
    return exit_code


def write_audit_report(report: dict[str, Any], repo_root: Path, config: AdoConfig) -> None:
    if not config.audit_dir:
        return
    audit_dir = repo_root / config.audit_dir
    audit_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    suffix = "apply" if report.get("mode") == "apply" else "dry-run"
    report_path = audit_dir / f"{timestamp}-{suffix}.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")


def run_comment(args: argparse.Namespace, repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    client = build_client(config, repo_root)
    items_by_key = index_items(items)
    work_item_id = args.ado_id
    if work_item_id is None:
        item = resolve_item(items_by_key, args.repo_key)
        if item.work_item_id is None:
            raise AdoSyncError(f"{item.repo_key} has no ado_work_item_id.")
        work_item_id = item.work_item_id
    client.add_comment(int(work_item_id), args.text)
    print(f"Commented on work item {work_item_id}.")
    return 0


def run_comment_commit(args: argparse.Namespace, repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    client = build_client(config, repo_root)
    items_by_key = index_items(items)
    onboarding = load_project_onboarding(repo_root)
    item = resolve_item(items_by_key, args.repo_key)
    if item.work_item_id is None:
        raise AdoSyncError(f"{item.repo_key} has no ado_work_item_id.")
    commit_url = args.commit_url
    if commit_url is None and onboarding is not None:
        commit_url = onboarding.build_commit_url(args.commit_sha)
    text = format_commit_comment(item, args.commit_number, args.commit_sha, args.summary, commit_url)
    client.add_comment(int(item.work_item_id), text)
    print(f"Commit comment posted for {item.repo_key}.")
    return 0


def run_comment_pr(args: argparse.Namespace, repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    client = build_client(config, repo_root)
    items_by_key = index_items(items)
    onboarding = load_project_onboarding(repo_root)
    item = resolve_item(items_by_key, args.repo_key)
    if item.work_item_id is None:
        raise AdoSyncError(f"{item.repo_key} has no ado_work_item_id.")
    pr_url = args.pr_url
    if pr_url is None and onboarding is not None:
        pr_url = onboarding.build_pr_url(args.pr_number)
    text = format_pr_comment(
        item,
        args.pr_number,
        pr_url,
        args.deliverable,
        args.implementation,
        args.verification,
        args.accepted,
    )
    client.add_comment(int(item.work_item_id), text)
    print(f"PR comment posted for {item.repo_key}.")
    return 0


def run_set_state(
    repo_root: Path,
    config: AdoConfig,
    items: list[PlanningItem],
    repo_key: str,
    new_status: str,
) -> int:
    items_by_key = index_items(items)
    item = resolve_item(items_by_key, repo_key)
    item.metadata["status"] = new_status
    client = build_client(config, repo_root)
    if item.work_item_id is None:
        item.write()
        return run_plan(repo_root, config, [item], apply_changes=True)
    existing = client.get_work_item(item.work_item_id)
    patch = build_state_only_patch(item, config, existing["rev"])
    updated = client.update_work_item(item.work_item_id, patch)
    desired_fields, parent_id = build_desired_fields(item, config, index_items(items))
    desired_hash = compute_desired_hash(desired_fields, parent_id)
    persist_sync_success(item, config, updated, desired_hash)
    print(f"State updated for {repo_key} -> {new_status}.")
    return 0


def run_pr_transition(args: argparse.Namespace, repo_root: Path, config: AdoConfig, items: list[PlanningItem]) -> int:
    mapped_status = config.pr_transition_map.get(args.event)
    if mapped_status is None:
        print(f"No configured transition for event {args.event}.")
        return 0
    return run_set_state(repo_root, config, items, args.repo_key, mapped_status)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Repository-first Azure DevOps sync.")
    parser.add_argument("--config", default=str(CONFIG_PATH), help="Path to ado_config.md")
    parser.add_argument("--validate", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--dry-run", action="store_true", help=argparse.SUPPRESS)
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("validate", help="Validate config, auth, and planning metadata.")

    seed_parser = subparsers.add_parser("seed-from-xlsx", help="Seed ADO IDs from export workbooks.")
    seed_parser.add_argument("--user-stories", required=True, help="Path to user story export workbook.")
    seed_parser.add_argument("--tasks", required=True, help="Path to task export workbook.")

    subparsers.add_parser("plan", help="Read repo files, query ADO, and write a dry-run report.")
    subparsers.add_parser("apply", help="Create or update ADO work items.")

    comment_parser = subparsers.add_parser("comment", help="Add a work item comment.")
    comment_parser.add_argument("--repo-key", help="Repo key for the item to comment on.")
    comment_parser.add_argument("--ado-id", type=int, help="Direct ADO work item ID.")
    comment_parser.add_argument("--text", required=True, help="Comment text.")

    state_parser = subparsers.add_parser("set-state", help="Update repo and ADO state for one item.")
    state_parser.add_argument("--repo-key", required=True, help="Repo key to update.")
    state_parser.add_argument("--status", required=True, help="Repo status to set.")

    pr_parser = subparsers.add_parser("pr-transition", help="Update ADO state from a PR event.")
    pr_parser.add_argument("--repo-key", required=True, help="Repo key to update.")
    pr_parser.add_argument("--event", required=True, help="PR event name, for example opened or merged.")

    commit_comment_parser = subparsers.add_parser("comment-commit", help="Add a formatted commit comment to a task item.")
    commit_comment_parser.add_argument("--repo-key", required=True, help="Repo key for the task item.")
    commit_comment_parser.add_argument("--commit-number", required=True, help="Human commit sequence number for the task.")
    commit_comment_parser.add_argument("--commit-sha", required=True, help="Commit SHA.")
    commit_comment_parser.add_argument("--summary", required=True, help="One or two sentence commit summary.")
    commit_comment_parser.add_argument("--commit-url", help="Optional explicit commit URL override.")

    pr_comment_parser = subparsers.add_parser("comment-pr", help="Add a formatted PR-readiness comment to a story item.")
    pr_comment_parser.add_argument("--repo-key", required=True, help="Repo key for the story item.")
    pr_comment_parser.add_argument("--pr-number", required=True, help="Pull request number.")
    pr_comment_parser.add_argument("--deliverable", required=True, help="Two or three sentence deliverable summary.")
    pr_comment_parser.add_argument("--implementation", required=True, help="Two or three sentence implementation summary.")
    pr_comment_parser.add_argument("--verification", required=True, help="Two or three sentence verification summary.")
    pr_comment_parser.add_argument("--accepted", action="append", required=True, help="Passed acceptance criterion. Repeat for each item.")
    pr_comment_parser.add_argument("--pr-url", help="Optional explicit PR URL override.")

    return parser


def execute_cli(argv: Sequence[str] | None = None, repo_root: Path = REPO_ROOT) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    config = AdoConfig.load(Path(args.config))
    items = load_items(repo_root, config)

    if args.validate and args.dry_run:
        print("Dry run only: use the 'plan' subcommand for remote ADO comparison.")
        return run_validate(repo_root, config, items)
    if args.validate:
        return run_validate(repo_root, config, items)
    if args.dry_run:
        return run_plan(repo_root, config, items, apply_changes=False)

    command = args.command or "validate"
    if command == "validate":
        return run_validate(repo_root, config, items)
    if command == "seed-from-xlsx":
        return run_seed_from_xlsx(args, repo_root, config, items)
    if command == "plan":
        return run_plan(repo_root, config, items, apply_changes=False)
    if command == "apply":
        return run_plan(repo_root, config, items, apply_changes=True)
    if command == "comment":
        if not args.repo_key and args.ado_id is None:
            raise AdoSyncError("comment requires --repo-key or --ado-id")
        return run_comment(args, repo_root, config, items)
    if command == "comment-commit":
        return run_comment_commit(args, repo_root, config, items)
    if command == "comment-pr":
        return run_comment_pr(args, repo_root, config, items)
    if command == "set-state":
        return run_set_state(repo_root, config, items, args.repo_key, args.status)
    if command == "pr-transition":
        return run_pr_transition(args, repo_root, config, items)
    raise AdoSyncError(f"Unsupported command: {command}")


def main(argv: Sequence[str] | None = None) -> int:
    try:
        return execute_cli(argv)
    except AdoSyncError as exc:
        print(f"ERROR: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

