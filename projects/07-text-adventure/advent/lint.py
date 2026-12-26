"""World linter CLI (task 18.1): static checks for a `.adv` world.

Usage::

    python -m advent.lint worlds/library/main.adv [--strict] [--quiet]

Loads the file (reporting parse errors compiler-style), then checks the built world for
authoring mistakes: unreachable rooms, rooms only reachable through hidden exits, one-way
exits, dead ends, door ids that are not items, empty descriptions, duplicate names and
aliases, and items that start nowhere. Exit status: 0 clean, 1 warnings under `--strict`
or any error, 2 the file could not be loaded.
"""
from __future__ import annotations

import sys
from collections import Counter, deque
from dataclasses import dataclass
from pathlib import Path

from .adverrors import load_report
from .advparser import BuiltWorld


@dataclass(frozen=True)
class Finding:
    """One lint result: severity is 'error' or 'warning'; `code` is a stable short id."""

    severity: str
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.severity}[{self.code}]: {self.message}"


def _reach(built: BuiltWorld, allow_hidden: bool) -> set[str]:
    rooms = built.world.rooms
    if built.start not in rooms:
        return set()
    seen, queue = {built.start}, deque([built.start])
    while queue:
        for ex in rooms[queue.popleft()].exits.values():
            if ex.hidden and not allow_hidden:
                continue
            if ex.target in rooms and ex.target not in seen:
                seen.add(ex.target)
                queue.append(ex.target)
    return seen


def lint_world(built: BuiltWorld) -> list[Finding]:
    """Run every check and return the findings, errors first."""
    w = built.world
    out: list[Finding] = []
    if not built.start:
        out.append(Finding("error", "no-start", "world has no `start:` room"))
    if not built.title:
        out.append(Finding("warning", "no-title", "world has no title"))
    anywhere = _reach(built, True)
    visible = _reach(built, False)
    for rid in sorted(set(w.rooms) - anywhere):
        out.append(Finding("warning", "unreachable",
                               f"room '{rid}' has no static path from the start (fine if a script opens it)"))
    for rid in sorted(anywhere - visible):
        out.append(Finding("warning", "hidden-only", f"room '{rid}' is reachable only through hidden exits"))
    for rid, room in w.rooms.items():
        if not room.description.strip():
            out.append(Finding("warning", "empty-room-desc", f"room '{rid}' has no description"))
        if not room.exits:
            out.append(Finding("warning", "dead-end", f"room '{rid}' has no exits"))
        for d, ex in room.exits.items():
            back = w.rooms[ex.target].exits.get(d.opposite) if ex.target in w.rooms else None
            if ex.target == rid:
                out.append(Finding("warning", "self-exit", f"room '{rid}' exit {d.value} leads to itself"))
            elif back is None or back.target != rid:
                out.append(Finding("warning", "one-way", f"exit {rid} {d.value} -> {ex.target} has no way back"))
            if ex.door and ex.door not in w.items:
                out.append(Finding("error", "bad-door", f"exit {rid} {d.value} uses door '{ex.door}', which is not an item"))
    for iid, item in w.items.items():
        if not item.description.strip():
            out.append(Finding("warning", "empty-item-desc", f"item '{iid}' has no description"))
        if w.item_location.get(iid) is None and iid not in built.pending_locations:
            out.append(Finding("warning", "no-location", f"item '{iid}' starts nowhere (fine if a script moves it)"))
    names = Counter(r.name.lower() for r in w.rooms.values())
    for name, n in sorted(names.items()):
        if n > 1:
            out.append(Finding("warning", "dup-room-name", f"{n} rooms are called '{name}'"))
    words: dict[str, list[str]] = {}
    for iid, item in w.items.items():
        for word in {item.name.lower(), *item.aliases}:
            words.setdefault(word, []).append(iid)
    for word, ids in sorted(words.items()):
        if len(ids) > 1:
            out.append(Finding("warning", "dup-noun", f"'{word}' names several items: {', '.join(sorted(ids))}"))
    out.sort(key=lambda f: f.severity != "error")
    return out


def summary(findings: list[Finding]) -> str:
    e = sum(f.severity == "error" for f in findings)
    wn = len(findings) - e
    return f"{e} error{'s' if e != 1 else ''}, {wn} warning{'s' if wn != 1 else ''}"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    strict = "--strict" in args
    quiet = "--quiet" in args
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print("usage: python -m advent.lint FILE.adv [--strict] [--quiet]")
        return 2
    status = 0
    for p in paths:
        built, report = load_report(Path(p))
        if built is None:
            print(report)
            status = max(status, 2)
            continue
        findings = lint_world(built)
        if not quiet:
            for f in findings:
                print(f"{p}: {f}")
        print(f"{p}: {summary(findings)}")
        if any(f.severity == "error" for f in findings) or (strict and findings):
            status = max(status, 1)
    return status


if __name__ == "__main__":
    sys.exit(main())
