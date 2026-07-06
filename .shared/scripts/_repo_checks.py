from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def repo_relative(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        return str(path)


def normalize_text(text: str) -> str:
    return " ".join(text.lower().split())


SKIPPED_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}


def iter_markdown_files(root: Path = REPO_ROOT) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.md")
        if not SKIPPED_DIRS.intersection(path.parts)
    )


@dataclass(order=True)
class Finding:
    severity: str
    path: str
    message: str


@dataclass
class Reporter:
    findings: list[Finding] = field(default_factory=list)

    def error(self, path: str | Path, message: str) -> None:
        self.findings.append(Finding("ERROR", _path_str(path), message))

    def warn(self, path: str | Path, message: str) -> None:
        self.findings.append(Finding("WARN", _path_str(path), message))

    def suggest(self, path: str | Path, message: str) -> None:
        self.findings.append(Finding("SUGGEST", _path_str(path), message))

    def render(self) -> str:
        ordered = sorted(
            self.findings,
            key=lambda item: (
                _severity_rank(item.severity),
                item.path.lower(),
                item.message.lower(),
            ),
        )
        lines = [f"{item.severity} {item.path}: {item.message}" for item in ordered]
        lines.append(self.summary_line())
        return "\n".join(lines)

    def summary_line(self) -> str:
        counts = {
            "ERROR": sum(1 for item in self.findings if item.severity == "ERROR"),
            "WARN": sum(1 for item in self.findings if item.severity == "WARN"),
            "SUGGEST": sum(1 for item in self.findings if item.severity == "SUGGEST"),
        }
        return (
            "SUMMARY "
            f"errors={counts['ERROR']} "
            f"warnings={counts['WARN']} "
            f"suggestions={counts['SUGGEST']}"
        )

    def exit_code(self) -> int:
        return 1 if any(item.severity == "ERROR" for item in self.findings) else 0


def _path_str(path: str | Path) -> str:
    if isinstance(path, Path):
        return repo_relative(path)
    return str(path).replace("\\", "/")


def _severity_rank(severity: str) -> int:
    order = {"ERROR": 0, "WARN": 1, "SUGGEST": 2}
    return order.get(severity, 99)
