"""Dark rooms (task 6.2): rooms without light hide their description and loose items.

A room is marked dark with `set_dark`. The player can see there only while a lit light source
(see `advent.light`) is carried or lying in the room. Without light, `look` and room entry print
a pitch-dark message, and items lying in the room are not visible (carried items still are).
"""
from __future__ import annotations

from .light import has_light
from .player import Player
from .world import World

DARK_TEXT = "It is pitch dark. You can't see a thing."


def _dark_rooms(world: World) -> set[str]:
    return world.__dict__.setdefault("dark_rooms", set())


def set_dark(world: World, room_id: str, dark: bool = True) -> None:
    """Mark (or unmark) a room as naturally dark."""
    world.room(room_id)  # raises KeyError for an unknown room
    if dark:
        _dark_rooms(world).add(room_id)
    else:
        _dark_rooms(world).discard(room_id)


def is_dark_room(world: World, room_id: str) -> bool:
    return room_id in _dark_rooms(world)


def can_see(world: World, player: Player) -> bool:
    """True if the player's room is lit naturally or the player has a light."""
    return not is_dark_room(world, player.location) or has_light(world, player)
