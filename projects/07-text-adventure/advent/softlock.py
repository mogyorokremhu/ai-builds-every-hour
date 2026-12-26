"""Reachability / softlock analyser (task 18.3).

Usage::

    python -m advent.softlock worlds/cellar.adv [--quiet]

Works on the parsed `.adv` spec. It plays an optimistic "collect everything" game: starting in
the start room it walks open and hidden exits, unlocks any locked door whose key it holds, and
picks up every item lying in a visited room (or inside an item that is itself reachable). It then
reports what can never be reached: rooms, items, and doors whose key is missing, unobtainable
or locked behind the very door it opens. Rooms that only a script opens (hidden vaults) are
reported too; read those as notes, not bugs. Exit status: 0 clean, 1 problems, 2 load failure.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

from .advinclude import load_file
from .advparser import SectionSpec, WorldSpec
from .adverrors import format_issues


@dataclass(frozen=True)
class Problem:
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass
class Analysis:
    rooms_reached: set[str]
    items_held: set[str]
    problems: list[Problem]


def _door_of(ex) -> str | None:
    return ex.options.get("door")


def analyse(spec: WorldSpec) -> Analysis:
    """Simulate unlimited collecting and return what is reachable plus the problems found."""
    rooms = {s.id: s for s in spec.rooms}
    items = {s.id: s for s in spec.items}
    start = str(spec.world.props.get("start", "")) if spec.world else ""
    problems: list[Problem] = []
    if start not in rooms:
        return Analysis(set(), set(), [Problem("no-start", f"start room '{start}' does not exist")])

    def locked(door: SectionSpec) -> bool:
        return bool(door.props.get("locked", False))

    held: set[str] = set()
    places: set[str] = set()
    seen = {start}
    changed = True
    while changed:
        changed = False
        for rid in list(seen):
            for ex in rooms[rid].exits:
                if ex.target not in rooms or ex.target in seen:
                    continue
                door = items.get(_door_of(ex) or "")
                if door is not None and locked(door):
                    key = door.props.get("key")
                    if key is None or str(key) not in held:
                        continue
                seen.add(ex.target)
                changed = True
        for iid, it in items.items():
            if iid in places:
                continue
            loc = str(it.props.get("location", ""))
            if loc in seen or loc in places:
                if it.props.get("container") and locked(it):
                    key = it.props.get("key")
                    if key is None or str(key) not in held:
                        continue
                places.add(iid)
                if it.props.get("portable", True) is not False:
                    held.add(iid)
                changed = True

    for rid in sorted(set(rooms) - seen):
        problems.append(Problem("room-locked-out", f"room '{rid}' can never be entered even with every reachable item"))
    for iid, it in sorted(items.items()):
        loc = it.props.get("location")
        if loc is None or iid in places or it.props.get("portable", True) is False:
            continue
        problems.append(Problem("item-unobtainable", f"item '{iid}' (in '{loc}') can never be picked up"))
    seen_doors: set[str] = set()
    for rid, room in sorted(rooms.items()):
        for ex in room.exits:
            did = _door_of(ex)
            if not did or did in seen_doors:
                continue
            seen_doors.add(did)
            door = items.get(did)
            if door is None or not locked(door):
                continue
            key = door.props.get("key")
            if key is None:
                problems.append(Problem("no-key", f"door '{did}' is locked but names no key"))
            elif str(key) not in items:
                problems.append(Problem("bad-key", f"door '{did}' wants key '{key}', which is not an item"))
            elif str(key) not in held:
                problems.append(Problem("key-unobtainable", f"door '{did}' needs '{key}', which can never be picked up"))
    problems.extend(_circular(rooms, items, seen, held))
    return Analysis(seen, held, problems)


def _circular(rooms, items, seen, held) -> list[Problem]:
    """A key lying in a room only reachable through the door that key opens."""
    out = []
    for rid, room in sorted(rooms.items()):
        for ex in room.exits:
            door = items.get(_door_of(ex) or "")
            if door is None or not door.props.get("locked"):
                continue
            key = items.get(str(door.props.get("key", "")))
            if key is None or ex.target in seen:
                continue
            if str(key.props.get("location", "")) == ex.target:
                out.append(Problem("circular-key", f"key '{key.id}' lies in '{ex.target}', behind the door '{door.id}' it opens"))
    return out


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    quiet = "--quiet" in args
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print("usage: python -m advent.softlock FILE.adv [--quiet]")
        return 2
    status = 0
    for p in paths:
        spec = load_file(p)
        if spec.issues:
            print(format_issues(spec.issues, Path(p).name, {}, 0))
            status = 2
            continue
        res = analyse(spec)
        if not quiet:
            for pr in res.problems:
                print(f"{p}: {pr}")
        print(f"{p}: {len(res.rooms_reached)} rooms reachable, {len(res.items_held)} items collectable, "
              f"{len(res.problems)} problem{'s' if len(res.problems) != 1 else ''}")
        if res.problems:
            status = max(status, 1)
    return status


if __name__ == "__main__":
    sys.exit(main())
