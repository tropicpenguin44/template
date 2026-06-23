from __future__ import annotations

import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _repo_checks import REPO_ROOT, Reporter, iter_markdown_files, read_text, repo_relative


MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
AUTHORITY_PATH_RE = re.compile(r"`((?:\.{1,2}/)?[A-Za-z0-9_.\-/]+/?)`")


def main() -> int:
    reporter = Reporter()
    markdown_files = iter_markdown_files()
    check_markdown_links(markdown_files, reporter)
    check_document_authority(reporter)
    print(reporter.render())
    return reporter.exit_code()


def check_markdown_links(markdown_files: list[Path], reporter: Reporter) -> None:
    for path in markdown_files:
        text = read_text(path)
        for target in MARKDOWN_LINK_RE.findall(text):
            if is_external_link(target) or target.startswith("#"):
                continue
            resolved = resolve_link_target(path, target)
            if resolved is None or not resolved.exists():
                reporter.error(
                    repo_relative(path),
                    f"stale markdown link target: {target}",
                )


def check_document_authority(reporter: Reporter) -> None:
    authority_path = REPO_ROOT / "docs/document_authority.md"
    if not authority_path.exists():
        reporter.error("docs/document_authority.md", "authoritative document is missing")
        return

    authority_text = read_text(authority_path)
    matched_paths = sorted(set(AUTHORITY_PATH_RE.findall(authority_text)))
    for rel_target in matched_paths:
        if rel_target.endswith("/") or rel_target.endswith("\\"):
            target_path = REPO_ROOT / rel_target.rstrip("/\\")
        else:
            target_path = REPO_ROOT / rel_target
        if not target_path.exists():
            reporter.error(
                repo_relative(authority_path),
                f"authority map references missing path {rel_target}",
            )

    if "docs/adr/" in authority_text:
        adr_dir = REPO_ROOT / "docs/adr"
        has_index = (adr_dir / "README.md").exists() or (adr_dir / "index.md").exists()
        adr_files = list(
            path
            for path in adr_dir.glob("*.md")
            if path.name.lower() not in {"readme.md", "index.md"}
        )
        if adr_files and not has_index:
            reporter.warn(
                repo_relative(authority_path),
                "authority map points to docs/adr/ but no ADR index file exists yet",
            )


def is_external_link(target: str) -> bool:
    lowered = target.lower()
    return lowered.startswith(("http://", "https://", "mailto:"))


def resolve_link_target(source_path: Path, target: str) -> Path | None:
    clean_target = target.split("#", 1)[0].strip()
    if not clean_target:
        return source_path

    if clean_target.startswith("/"):
        windows_repo = str(REPO_ROOT).replace("\\", "/").lower()
        normalized = clean_target.lower()
        if normalized.startswith(f"/{windows_repo}"):
            suffix = clean_target[len(windows_repo) + 1 :]
            candidate = REPO_ROOT / suffix.lstrip("/\\")
            return trim_optional_line_suffix(candidate)
        return trim_optional_line_suffix(Path(clean_target.lstrip("/")))

    candidate = (source_path.parent / clean_target).resolve()
    return trim_optional_line_suffix(candidate)


def trim_optional_line_suffix(path: Path) -> Path:
    text = str(path)
    if ":" not in text:
        return Path(text)
    prefix, suffix = text.rsplit(":", 1)
    if suffix.isdigit():
        return Path(prefix)
    return Path(text)


if __name__ == "__main__":
    raise SystemExit(main())
