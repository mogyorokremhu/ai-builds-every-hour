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
