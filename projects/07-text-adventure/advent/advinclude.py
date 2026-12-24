"""`@include` support for `.adv` files (task 10.5).

`load_file(path)` parses a file, follows every `@include other.adv` (paths are relative to the
including file), detects include cycles and merges everything into one `WorldSpec`. Included
sections come first (in include order), then the file's own sections. Issues from included
files carry their file name in `ParseIssue.source`.
"""
from __future__ import annotations

from pathlib import Path

from .advparser import BuiltWorld, ParseIssue, WorldSpec, build_world, parse_world

MAX_DEPTH = 16


def _merge(into: WorldSpec, part: WorldSpec, source: str, at_line: int) -> None:
    """Add `part` (an included file's spec) into `into`, reporting clashes at `at_line`."""
    for issue in part.issues:
        into.issues.append(issue if issue.source else ParseIssue(issue.line, issue.message, source))
    if part.world is not None:
        if into.world is None:
            into.world = part.world
        else:
            into.issues.append(ParseIssue(at_line, f"{source} has a second @world section"))
    for kind in ("rooms", "items", "actors"):
        for sec in getattr(part, kind):
            if sec.id in into.ids():
                into.issues.append(ParseIssue(at_line, f"duplicate id '{sec.id}' from {source}"))
            else:
                getattr(into, kind).append(sec)


def _load(path: Path, stack: tuple[Path, ...]) -> WorldSpec:
    text = path.read_text(encoding="utf-8")
    own = parse_world(text)
    result = WorldSpec()
    for line, rel in own.includes:
        target = (path.parent / rel).resolve()
        if target in stack or target == path.resolve():
            chain = " -> ".join(p.name for p in (*stack, target))
            result.issues.append(ParseIssue(line, f"include cycle: {chain}"))
        elif len(stack) >= MAX_DEPTH:
            result.issues.append(ParseIssue(line, f"includes nested deeper than {MAX_DEPTH}"))
        elif not target.is_file():
            result.issues.append(ParseIssue(line, f"cannot include '{rel}': file not found"))
        else:
            _merge(result, _load(target, (*stack, path.resolve())), rel, line)
    _merge(result, own, "", 0)
    result.includes = own.includes
    return result


def load_file(path: str | Path) -> WorldSpec:
    """Parse `path` and everything it includes into a single WorldSpec."""
    spec = _load(Path(path).resolve(), ())
    spec.issues.sort(key=lambda i: (i.source, i.line))
    return spec


def build_file(path: str | Path) -> BuiltWorld:
    """Load a (possibly multi-file) world; ValueError lists every issue with its file."""
    spec = load_file(path)
    if spec.issues:
        raise ValueError("; ".join(
            f"{i.source + ':' if i.source else ''}{i.line}: {i.message}" for i in spec.issues))
    return build_world(spec)
