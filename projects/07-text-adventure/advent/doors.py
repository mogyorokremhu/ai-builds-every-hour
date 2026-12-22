"""Doors (task 5.1): `Door` items attached to exits, and the passage check."""
from __future__ import annotations

from dataclasses import dataclass

from .items import Item
from .model import Direction, Exit
from .world import World


@dataclass
class Door(Item):
    """A fixed item that sits in an exit and may block it while closed."""

    is_open: bool = False
    locked: bool = False
    key_id: str | None = None  # item id that fits the lock (used by task 5.3)

    def __post_init__(self) -> None:
        Item.__post_init__(self)
        self.portable = False
        if self.locked and self.is_open:
            raise ValueError("a door cannot be open and locked at once")

    @property
    def state(self) -> str:
        if self.is_open:
            return "open"
        return "closed and locked" if self.locked else "closed"

    def examine(self) -> str:
        return f"{self.description} It is {self.state}."


def attach_door(world: World, room_id: str, direction: Direction, door: Door,
                two_way: bool = True) -> Door:
    """Register `door`, set it on the exit `room_id --direction-->`.

    With `two_way` (default) the exit back from the destination gets the same door,
    so both sides share one open/closed state. The door item lives in `room_id`.
    """
    room = world.room(room_id)
    ex = room.exit_toward(direction)
    if ex is None:
        raise ValueError(f"{room_id} has no {direction.value} exit")
    if door.id not in world.items:
        world.add_item(door, room_id)
    room.exits[direction] = Exit(direction, ex.target, ex.description, door.id)
    if two_way:
        back = world.room(ex.target).exit_toward(direction.opposite)
        if back is not None and back.target == room_id:
            world.room(ex.target).exits[direction.opposite] = Exit(
                back.direction, back.target, back.description, door.id)
    return door


def door_of(world: World, room_id: str, direction: Direction) -> Door | None:
    """The door on a room's exit in that direction, if any."""
    ex = world.room(room_id).exit_toward(direction)
    if ex is None or ex.door is None:
        return None
    item = world.items.get(ex.door)
    return item if isinstance(item, Door) else None


def doors_in_room(world: World, room_id: str) -> list[tuple[Direction, Door]]:
    """Every (direction, door) pair on the exits of a room, in compass order."""
    room = world.room(room_id)
    found = []
    for d in Direction:
        door = door_of(world, room_id, d)
        if door is not None:
            found.append((d, door))
    return found


def passage_block(world: World, room_id: str, direction: Direction) -> str | None:
    """Refusal text if a door stops the player going this way, else None."""
    door = door_of(world, room_id, direction)
    if door is None or door.is_open:
        return None
    if door.locked:
        return f"The {door.name} is locked."
    return f"The {door.name} is closed."


def open_door(door: Door) -> str:
    """Open `door` if it is closed and unlocked; return the message to show."""
    if door.is_open:
        return f"The {door.name} is already open."
    if door.locked:
        return f"The {door.name} is locked."
    door.is_open = True
    return f"You open the {door.name}."


def close_door(door: Door) -> str:
    """Close an open door; return the message to show."""
    if not door.is_open:
        return f"The {door.name} is already closed."
    door.is_open = False
    return f"You close the {door.name}."


def find_door(world: World, room_id: str, phrase: str) -> Door | None:
    """Find a door on the exits of `room_id` by name, alias or direction word.

    Works from either side of a two-way door (the item itself only lives in one room).
    """
    phrase = phrase.strip().lower()
    if not phrase:
        return None
    pairs = doors_in_room(world, room_id)
    try:
        wanted = Direction.parse(phrase.split()[0])
    except ValueError:
        wanted = None
    for d, door in pairs:
        if phrase == door.name.lower() or phrase in door.aliases or door.matches(phrase):
            return door
    for d, door in pairs:
        if d is wanted:
            return door
    if phrase in ("door", "gate"):
        return pairs[0][1] if pairs else None
    return None
