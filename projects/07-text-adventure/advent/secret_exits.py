"""Hidden and one-way exits (task 5.5).

* A hidden exit is invisible (not in the exit list, not walkable) until revealed.
* A one-way exit is an exit with no matching exit back from the destination.
* `search` reveals every hidden exit in the room.
"""
from __future__ import annotations

from dataclasses import replace

from .model import Direction, Exit, Room
from .parser import Command
from .verbs import Context, registry


def connect_one_way(a: Room, direction: Direction, b: Room, description: str = "") -> Exit:
    """Add only `a --direction--> b`; b gets no way back."""
    return a.add_exit(direction, b.id, description)


def add_hidden_exit(room: Room, direction: Direction, target: str,
                    description: str = "") -> Exit:
    """Add an exit that stays secret until `reveal_exit` / `search`."""
    ex = Exit(direction, target, description, None, True)
    room.exits[direction] = ex
    return ex


def hidden_exits(room: Room) -> list[Direction]:
    """Directions of the still-hidden exits of a room, in compass order."""
    return [d for d in Direction if d in room.exits and room.exits[d].hidden]


def reveal_exit(room: Room, direction: Direction) -> bool:
    """Make a hidden exit visible; False if there was nothing hidden there."""
    ex = room.exits.get(direction)
    if ex is None or not ex.hidden:
        return False
    room.exits[direction] = replace(ex, hidden=False)
    return True


def is_one_way(room: Room, direction: Direction, world) -> bool:
    """True if the exit exists but the destination has no exit leading back here."""
    ex = room.exit_toward(direction)
    if ex is None:
        return False
    back = world.room(ex.target).exit_toward(direction.opposite)
    return back is None or back.target != room.id


@registry.register("search")
def search(ctx: Context, cmd: Command) -> str:
    """'search' reveals every secret exit in the current room."""
    room = ctx.world.room(ctx.player.location)
    found = hidden_exits(room)
    if not found:
        return "You search carefully but find nothing unusual."
    for d in found:
        reveal_exit(room, d)
    names = ", ".join(d.value for d in found)
    return f"You discover a hidden way: {names}."
