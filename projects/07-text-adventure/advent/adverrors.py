"""Loader error messages with line numbers (task 10.6).

Turns `ParseIssue`s into compiler-style messages::

    cellar.adv:12: unknown key 'colour'
        12 | colour: red
           | ^

`format_issue` renders one issue (with a source excerpt and caret when the text is
available), `format_issues` renders all of them plus a count, and `load_report`
loads a file (with includes) and returns the built world or the formatted report.
"""
from __future__ import annotations

from pathlib import Path

from .advinclude import load_file
from .advparser import BuiltWorld, ParseIssue, build_world


class WorldLoadError(ValueError):
    """Raised by `load_world_file`; `.issues` holds the raw issues, str() the report."""

    def __init__(self, report: str, issues: list[ParseIssue]):
        super().__init__(report)
        self.issues = issues


def excerpt(lines: list[str], line: int, context: int = 0) -> list[str]:
    """Numbered source lines around 1-based `line`; empty if out of range."""
    if not 1 <= line <= len(lines):
        return []
    lo, hi = max(1, line - context), min(len(lines), line + context)
    width = len(str(hi))
    return [f"  {n:>{width}} | {lines[n - 1].rstrip()}" for n in range(lo, hi + 1)]


def format_issue(issue: ParseIssue, name: str = "<world>", sources: dict[str, list[str]] | None = None,
                 context: int = 0) -> str:
    """One issue as `file:line: message` followed by an excerpt when available."""
    where = issue.source or name
    head = f"{where}:{issue.line}: {issue.message}"
    lines = (sources or {}).get(issue.source or name)
    if not lines:
        return head
    body = excerpt(lines, issue.line, context)
    if not body:
        return head
    width = len(str(min(len(lines), issue.line + context)))
    stripped = lines[issue.line - 1]
    indent = len(stripped) - len(stripped.lstrip())
    caret = f"  {' ' * width} | {' ' * indent}^"
    # caret goes under the line the issue points at
    target = body[min(context, issue.line - 1)]
    out = [head]
    for row in body:
        out.append(row)
        if row is target:
            out.append(caret)
    return "\n".join(out)


def format_issues(issues: list[ParseIssue], name: str = "<world>",
                  sources: dict[str, list[str]] | None = None, context: int = 0) -> str:
    """All issues, in order, ending with a count line."""
    if not issues:
        return "no problems found"
    parts = [format_issue(i, name, sources, context) for i in issues]
    n = len(issues)
    parts.append(f"{n} problem{'s' if n != 1 else ''} found")
    return "\n".join(parts)


def _read_sources(path: Path, issues: list[ParseIssue]) -> dict[str, list[str]]:
    sources: dict[str, list[str]] = {}
    for key in {i.source for i in issues}:
        p = Path(key) if key else path
        if not p.is_absolute():
            p = path.parent / p
        try:
            sources[key or path.name] = p.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
    return sources


def load_report(path: str | Path, context: int = 0) -> tuple[BuiltWorld | None, str]:
    """Load `path`; return (world, "") on success or (None, formatted report)."""
    path = Path(path)
    spec = load_file(path)
    if spec.issues:
        sources = _read_sources(path, spec.issues)
        return None, format_issues(spec.issues, path.name, sources, context)
    return build_world(spec), ""


def load_world_file(path: str | Path, context: int = 0) -> BuiltWorld:
    """Like `load_report` but raises `WorldLoadError` carrying the formatted report."""
    world, report = load_report(path, context)
    if world is None:
        raise WorldLoadError(report, load_file(path).issues)
    return world
