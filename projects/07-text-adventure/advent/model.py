"""Core world model: directions, exits and rooms."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Direction(Enum):
    """The ten compass/vertical directions an exit can point in."""

    NORTH = "north"
    SOUTH = "south"
    EAST = "east"
    WEST = "west"
    NORTHEAST = "northeast"
    NORTHWEST = "northwest"
    SOUTHEAST = "southeast"
    SOUTHWEST = "southwest"
    UP = "up"
    DOWN = "down"

    @property
    def opposite(self) -> "Direction":
        return _OPPOSITES[self]

    @property
    def short(self) -> str:
        return _SHORT[self]

    @classmethod
    def parse(cls, word: str) -> "Direction":
        """Turn 'n', 'North', 'ne', 'u' ... into a Direction (ValueError if unknown)."""
        w = word.strip().lower()
        if w in _BY_WORD:
            return _BY_WORD[w]
        raise ValueError(f"not a direction: {word!r}")

    @classmethod
    def is_direction(cls, word: str) -> bool:
        return word.strip().lower() in _BY_WORD


_OPPOSITES = {
    Direction.NORTH: Direction.SOUTH, Direction.SOUTH: Direction.NORTH,
    Direction.EAST: Direction.WEST, Direction.WEST: Direction.EAST,
    Direction.NORTHEAST: Direction.SOUTHWEST, Direction.SOUTHWEST: Direction.NORTHEAST,
    Direction.NORTHWEST: Direction.SOUTHEAST, Direction.SOUTHEAST: Direction.NORTHWEST,
    Direction.UP: Direction.DOWN, Direction.DOWN: Direction.UP,
}
_SHORT = {
    Direction.NORTH: "n", Direction.SOUTH: "s", Direction.EAST: "e", Direction.WEST: "w",
    Direction.NORTHEAST: "ne", Direction.NORTHWEST: "nw", Direction.SOUTHEAST: "se",
    Direction.SOUTHWEST: "sw", Direction.UP: "u", Direction.DOWN: "d",
}
_BY_WORD = {d.value: d for d in Direction}
_BY_WORD.update({s: d for d, s in _SHORT.items()})


@dataclass(frozen=True)
class Exit:
    """A one-way connection from a room to another room (by room id)."""

    direction: Direction
    target: str
    description: str = ""  # optional text shown by 'look north'
    door: str | None = None  # id of a door item (used from phase 5)
    hidden: bool = False  # secret exits are not listed or usable until revealed (task 5.5)


@dataclass
class Room:
    """A location in the world."""

    id: str
    name: str
    description: str
    exits: dict[Direction, Exit] = field(default_factory=dict)
    visited: bool = False

    def add_exit(self, direction: Direction, target: str,
                 description: str = "", door: str | None = None) -> Exit:
        """Add (or replace) an exit and return it."""
        ex = Exit(direction, target, description, door)
        self.exits[direction] = ex
        return ex

    def exit_toward(self, direction: Direction) -> Exit | None:
        return self.exits.get(direction)

    def exit_list(self) -> str:
        """'north, east and up', or 'none' when the room is a dead end."""
        names = [d.value for d in Direction if d in self.exits and not self.exits[d].hidden]
        if not names:
            return "none"
        if len(names) == 1:
            return names[0]
        return ", ".join(names[:-1]) + " and " + names[-1]

    def describe(self, brief: bool = False) -> str:
        """Full text for 'look'; brief mode (revisits) is just the name + exits."""
        if brief:
            return f"{self.name}\nExits: {self.exit_list()}."
        return f"{self.name}\n{self.description}\nExits: {self.exit_list()}."


def connect(a: Room, direction: Direction, b: Room) -> None:
    """Two-way link: a --direction--> b and b --opposite--> a."""
    a.add_exit(direction, b.id)
    b.add_exit(direction.opposite, a.id)
