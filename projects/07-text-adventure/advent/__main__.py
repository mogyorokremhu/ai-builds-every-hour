"""Tiny walkable demo of the world model: python -m advent --text"""
from __future__ import annotations

import sys

from .model import Direction, Room, connect


def build_demo() -> dict[str, Room]:
    hall = Room("hall", "Entrance Hall", "Dust hangs in the light from a cracked skylight.")
    lib = Room("library", "Library", "Shelves reach the ceiling; most books have rotted away.")
    cellar = Room("cellar", "Cellar", "Cold stone walls drip steadily.")
    connect(hall, Direction.EAST, lib)
    connect(hall, Direction.DOWN, cellar)
    return {r.id: r for r in (hall, lib, cellar)}


def main(argv: list[str] | None = None) -> int:
    rooms = build_demo()
    here = rooms["hall"]
    print("ADVENT demo (world model only). Type a direction, 'look' or 'quit'.\n")
    print(here.describe())
    here.visited = True
    while True:
        try:
            line = input("> ").strip().lower()
        except EOFError:
            return 0
        if line in ("quit", "q"):
            return 0
        if line in ("look", "l"):
            print(here.describe())
        elif line.startswith("go "):
            line = line[3:]
        if Direction.is_direction(line):
            ex = here.exit_toward(Direction.parse(line))
            if ex is None:
                print("You can't go that way.")
                continue
            here = rooms[ex.target]
            print(here.describe(brief=here.visited))
            here.visited = True
        elif line not in ("look", "l", ""):
            print("I only understand directions, 'look' and 'quit' so far.")


if __name__ == "__main__":
    sys.exit(main())
