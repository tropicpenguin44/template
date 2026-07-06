from __future__ import annotations

import difflib
import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _repo_checks import REPO_ROOT, Reporter, normalize_text, read_text, repo_relative


REQUIRED_TEMPLATE_FILES = [
    ".shared/templates/app-repo/AGENTS.md",
    ".shared/templates/app-repo/CLAUDE.md",
    ".shared/templates/app-repo/README.md",
    ".shared/templates/app-repo/.github/pull_request_template.md",
    ".shared/templates/app-repo/.gitignore",
    ".shared/standards/templates/adr-template.md",
    ".shared/standards/templates/commit-message-template.txt",
    ".shared/standards/templates/deliverable-template.md",
    ".shared/standards/templates/milestone-template.md",
    ".shared/standards/templates/pr-template.md",
    ".shared/standards/templates/project-charter-template.md",
    ".shared/standards/templates/review-report-template.md",
    ".shared/standards/templates/story-plan-template.md",
    ".shared/standards/templates/task-spec-template.md",
]

REQUIRED_CORE_DOCS = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "ONBOARDING.md",
    "pipeline-howto.md",
    ".shared/standards/council-personas.md",
    ".shared/standards/repo-layout.md",
    "planning/repos.md",
    ".github/pull_request_template.md",
    ".shared/scripts/_repo_checks.py",
    "docs/document_authority.md",
    "src/README.md",
    "tests/README.md",
    "planning/milestones/README.md",
    "planning/milestones/sprints/user-stories/README.md",
    "planning/reviews/README.md",
    "pytest.ini",
]


def main() -> int:
    reporter = Reporter()
    check_required_files(reporter)
    check_wrapper_coverage(reporter)
    check_wrapper_contracts(reporter)
    check_duplicate_provider_instructions(reporter)
    check_adr_index(reporter)
    check_generated_artifacts(reporter)
    print(reporter.render())
    return reporter.exit_code()


def check_required_files(reporter: Reporter) -> None:
    for rel_path in REQUIRED_CORE_DOCS + REQUIRED_TEMPLATE_FILES:
        path = REPO_ROOT / rel_path
        if not path.exists():
            reporter.error(rel_path, "required scaffold file is missing")


def check_wrapper_coverage(reporter: Reporter) -> None:
    shared_skills = {
        path.parent.name: path
        for path in (REPO_ROOT / ".shared/skills").glob("*/SKILL.md")
    }
    shared_agents = {
        path.parent.name: path
        for path in (REPO_ROOT / ".shared/agents").glob("*/SPEC.md")
    }

    for name in sorted(shared_skills):
        claude_wrapper = REPO_ROOT / ".claude/skills" / name / "SKILL.md"
        if not claude_wrapper.exists():
            reporter.warn(
                repo_relative(shared_skills[name]),
                f"missing Claude skill wrapper at .claude/skills/{name}/SKILL.md",
            )
        codex_wrapper = REPO_ROOT / ".agents/skills" / name / "SKILL.md"
        if not codex_wrapper.exists():
            reporter.suggest(
                repo_relative(shared_skills[name]),
                f"missing Codex skill wrapper at .agents/skills/{name}/SKILL.md",
            )

    for name in sorted(shared_agents):
        claude_wrapper = REPO_ROOT / ".claude/agents" / f"{name}.md"
        if not claude_wrapper.exists():
            reporter.warn(
                repo_relative(shared_agents[name]),
                f"missing Claude agent wrapper at .claude/agents/{name}.md",
            )
        codex_wrapper = REPO_ROOT / ".agents/agents" / f"{name}.md"
        if not codex_wrapper.exists():
            reporter.suggest(
                repo_relative(shared_agents[name]),
                f"missing Codex/provider-neutral agent wrapper at .agents/agents/{name}.md",
            )


def check_wrapper_contracts(reporter: Reporter) -> None:
    for wrapper, canonical in iter_wrapper_pairs():
        wrapper_text = read_text(wrapper)
        canonical_rel = repo_relative(canonical)
        if "AGENTS.md" not in wrapper_text:
            reporter.warn(
                repo_relative(wrapper),
                "wrapper does not mention AGENTS.md as the repo-wide contract",
            )
        if canonical_rel not in wrapper_text.replace("\\", "/"):
            reporter.warn(
                repo_relative(wrapper),
                f"wrapper does not link to canonical shared spec {canonical_rel}",
            )


def check_duplicate_provider_instructions(reporter: Reporter) -> None:
    for wrapper, canonical in iter_wrapper_pairs():
        wrapper_text = normalize_text(read_text(wrapper))
        canonical_text = normalize_text(read_text(canonical))
        if not wrapper_text or not canonical_text:
            continue
        similarity = difflib.SequenceMatcher(a=wrapper_text, b=canonical_text).ratio()
        if similarity >= 0.72:
            reporter.warn(
                repo_relative(wrapper),
                f"wrapper appears overly similar to canonical spec ({similarity:.2f}); keep provider instructions thin",
            )


def check_adr_index(reporter: Reporter) -> None:
    adr_dir = REPO_ROOT / "docs/adr"
    index_candidates = [adr_dir / "README.md", adr_dir / "index.md"]
    existing_index = next((path for path in index_candidates if path.exists()), None)
    adr_files = sorted(
        path for path in adr_dir.glob("*.md") if path.name.lower() not in {"readme.md", "index.md"}
    )

    if adr_files and existing_index is None:
        reporter.error("docs/adr", "ADR files exist but no docs/adr/README.md or docs/adr/index.md was found")
        return

    if not adr_files and existing_index is None:
        reporter.suggest("docs/adr", "no ADR index exists yet; add docs/adr/README.md when the first ADR is accepted")
        return

    if existing_index is None:
        return

    index_text = read_text(existing_index)
    missing_entries = [repo_relative(path) for path in adr_files if path.name not in index_text]
    for missing in missing_entries:
        reporter.error(repo_relative(existing_index), f"ADR index is missing an entry for {missing}")


IGNORED_ENV_DIRS = {".venv", "venv", "node_modules", ".git"}


def in_ignored_env(path: Path) -> bool:
    return any(part in IGNORED_ENV_DIRS for part in path.parts)


def check_generated_artifacts(reporter: Reporter) -> None:
    for pycache_dir in REPO_ROOT.rglob("__pycache__"):
        if in_ignored_env(pycache_dir.relative_to(REPO_ROOT)):
            continue
        reporter.error(pycache_dir, "generated Python cache directory should not be committed")

    for compiled in REPO_ROOT.rglob("*.pyc*"):
        if in_ignored_env(compiled.relative_to(REPO_ROOT)):
            continue
        reporter.error(compiled, "generated Python bytecode should not be committed")

    test_outputs_dir = REPO_ROOT / "tests" / "test_outputs"
    for path in safe_walk_files(test_outputs_dir):
        reporter.error(path, "ephemeral test output should not be committed")


def safe_walk_files(root: Path) -> list[Path]:
    if not root.exists():
        return []
    discovered: list[Path] = []
    for current_root, dirnames, filenames in os.walk(root, topdown=True, onerror=lambda _: None):
        current = Path(current_root)
        dirnames[:] = [name for name in dirnames if name != ".pytest_cache"]
        for filename in filenames:
            discovered.append(current / filename)
    return sorted(discovered)


def iter_wrapper_pairs() -> list[tuple[Path, Path]]:
    pairs: list[tuple[Path, Path]] = []

    for canonical in (REPO_ROOT / ".shared/skills").glob("*/SKILL.md"):
        name = canonical.parent.name
        for wrapper in [
            REPO_ROOT / ".claude/skills" / name / "SKILL.md",
            REPO_ROOT / ".agents/skills" / name / "SKILL.md",
        ]:
            if wrapper.exists():
                pairs.append((wrapper, canonical))

    for canonical in (REPO_ROOT / ".shared/agents").glob("*/SPEC.md"):
        name = canonical.parent.name
        for wrapper in [
            REPO_ROOT / ".claude/agents" / f"{name}.md",
            REPO_ROOT / ".agents/agents" / f"{name}.md",
        ]:
            if wrapper.exists():
                pairs.append((wrapper, canonical))

    return sorted(pairs, key=lambda pair: (repo_relative(pair[0]).lower(), repo_relative(pair[1]).lower()))


if __name__ == "__main__":
    raise SystemExit(main())
