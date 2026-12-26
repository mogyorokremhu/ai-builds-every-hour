"""ASCII map generator CLI (task 18.2): draw a world's room graph on a text grid.

Usage::

    python -m advent.mapgen worlds/cellar.adv [--ids] [--hidden] [--width N]

Rooms are placed by walking outward from the start room and following compass exits
(north = up the page). A room that would land on an occupied cell is moved to the nearest
free cell and flagged in the notes. Boxes show `*` for the start room, `^`/`v` for up/down
exits and `~` for rooms with a door; hidden exits are skipped unless `--hidden` is given.
"""
from __future__ import annotations

import sys
from collections import deque
from pathlib import Path

from .adverrors import load_report
from .advparser import BuiltWorld
from .model import Direction

_OFFSETS = {
    Direction.NORTH: (0, -1), Direction.SOUTH: (0, 1),
    Direction.EAST: (1, 0), Direction.WEST: (-1, 0),
    Direction.NORTHEAST: (1, -1), Direction.NORTHWEST: (-1, -1),
    Direction.SOUTHEAST: (1, 1), Direction.SOUTHWEST: (-1, 1),
}


STRAY_LEVEL = 99


def place_rooms(built: BuiltWorld, hidden: bool = False) -> tuple[dict[str, tuple[int, int, int]], list[str]]:
    """Return ({room id: (col, row, level)}, notes).

    `up` / `down` exits change level (start level 0). Rooms with no exit path from the start
    go on a separate level 99 and are listed in the notes."""
    rooms = built.world.rooms
    pos: dict[str, tuple[int, int, int]] = {}
    taken: set[tuple[int, int, int]] = set()
    notes: list[str] = []
    if built.start not in rooms:
        return pos, ["world has no valid start room"]

    def nearest_free(cell: tuple[int, int, int]) -> tuple[int, int, int]:
        for r in range(1, 20):
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    c = (cell[0] + dx, cell[1] + dy, cell[2])
                    if max(abs(dx), abs(dy)) == r and c not in taken:
                        return c
        raise RuntimeError("map too crowded")

    def put(rid: str, cell: tuple[int, int, int]) -> None:
        if cell in taken:
            moved = nearest_free(cell)
            notes.append(f"'{rid}' overlapped another room and was moved {moved[0]-cell[0]:+d},{moved[1]-cell[1]:+d}")
            cell = moved
        pos[rid] = cell
        taken.add(cell)

    put(built.start, (0, 0, 0))
    queue = deque([built.start])
    while queue:
        rid = queue.popleft()
        for d, ex in rooms[rid].exits.items():
            if ex.hidden and not hidden:
                continue
            if ex.target in rooms and ex.target not in pos:
                x, y, z = pos[rid]
                if d in _OFFSETS:
                    ox, oy = _OFFSETS[d]
                    put(ex.target, (x + ox, y + oy, z))
                elif d is Direction.UP:
                    put(ex.target, (x, y, z + 1))
                else:
                    put(ex.target, (x, y, z - 1))
                queue.append(ex.target)
    stray = [r for r in rooms if r not in pos]
    if stray:
        for i, rid in enumerate(sorted(stray)):
            put(rid, (i, 0, STRAY_LEVEL))
        notes.append("no exit path from the start (shown on the 'unlinked' level): " + ", ".join(sorted(stray)))
    return pos, notes


def _label(built: BuiltWorld, rid: str, ids: bool, width: int) -> str:
    room = built.world.rooms[rid]
    text = rid if ids else room.name
    flags = ""
    if rid == built.start:
        flags += "*"
    if any(e.door for e in room.exits.values()):
        flags += "~"
    if Direction.UP in room.exits:
        flags += "^"
    if Direction.DOWN in room.exits:
        flags += "v"
    inner = width - 2
    body = text[: max(1, inner - len(flags) - (1 if flags else 0))]
    gap = inner - len(body) - len(flags)
    return "[" + body + " " * gap + flags + "]"


def _level_name(z: int) -> str:
    if z == STRAY_LEVEL:
        return "Unlinked rooms"
    return "Ground level" if z == 0 else f"Level {z:+d} ({'up' if z > 0 else 'down'})"


def _draw_level(built: BuiltWorld, cells: dict[str, tuple[int, int]], ids: bool, hidden: bool, width: int) -> list[str]:
    rooms = built.world.rooms
    minx = min(x for x, _ in cells.values())
    miny = min(y for _, y in cells.values())
    maxx = max(x for x, _ in cells.values())
    maxy = max(y for _, y in cells.values())
    gap = 3
    pitch = width + gap
    cols, nrows = (maxx - minx + 1) * pitch, (maxy - miny + 1) * 2
    grid = [[" "] * cols for _ in range(nrows)]

    def write(r: int, c: int, s: str) -> None:
        for i, ch in enumerate(s):
            if 0 <= r < nrows and 0 <= c + i < cols:
                grid[r][c + i] = ch

    for rid, (x, y) in cells.items():
        write((y - miny) * 2, (x - minx) * pitch, _label(built, rid, ids, width))
    for rid, (x, y) in cells.items():
        r0, c0 = (y - miny) * 2, (x - minx) * pitch
        for d, ex in rooms[rid].exits.items():
            if d not in _OFFSETS or ex.target not in cells or (ex.hidden and not hidden):
                continue
            if cells[ex.target] != (x + _OFFSETS[d][0], y + _OFFSETS[d][1]):
                continue  # displaced room: no connector drawn
            back = rooms[ex.target].exits.get(d.opposite)
            two_way = back is not None and back.target == rid
            if d is Direction.EAST:
                write(r0, c0 + width, ("-" if two_way else ">") * gap)
            elif d is Direction.SOUTH:
                write(r0 + 1, c0 + width // 2, "|" if two_way else "v")
            elif d is Direction.SOUTHEAST:
                write(r0 + 1, c0 + width + 1, "\\")
            elif d is Direction.SOUTHWEST:
                write(r0 + 1, c0 - 2, "/")
            elif d is Direction.NORTH and not two_way:
                write(r0 - 1, c0 + width // 2, "^")
            elif d is Direction.WEST and not two_way:
                write(r0, c0 - gap, "<")
            elif d is Direction.NORTHEAST and not two_way:
                write(r0 - 1, c0 + width + 1, "/")
            elif d is Direction.NORTHWEST and not two_way:
                write(r0 - 1, c0 - 2, "\\")
    return [ln for ln in ("".join(row).rstrip() for row in grid)]


def render(built: BuiltWorld, ids: bool = False, hidden: bool = False, width: int = 14) -> str:
    """Render the whole map as text: one block per level, then legend and notes."""
    pos, notes = place_rooms(built, hidden)
    if not pos:
        return "\n".join(notes)
    title = built.title or "(untitled world)"
    out = [title, "=" * len(title)]
    for z in sorted({z for _, _, z in pos.values()}):
        cells = {rid: (x, y) for rid, (x, y, zz) in pos.items() if zz == z}
        out += ["", f"-- {_level_name(z)} --", *_draw_level(built, cells, ids, hidden, width)]
    out += ["", "* start   ~ door   ^ up   v down   > one-way exit"]
    out += [f"note: {n}" for n in notes]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    ids, hidden = "--ids" in args, "--hidden" in args
    width = 14
    if "--width" in args:
        i = args.index("--width")
        try:
            width = max(8, int(args[i + 1]))
        except (IndexError, ValueError):
            print("--width needs a number")
            return 2
        del args[i:i + 2]
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print("usage: python -m advent.mapgen FILE.adv [--ids] [--hidden] [--width N]")
        return 2
    built, report = load_report(Path(paths[0]))
    if built is None:
        print(report)
        return 2
    print(render(built, ids=ids, hidden=hidden, width=width))
    return 0


if __name__ == "__main__":
    sys.exit(main())
