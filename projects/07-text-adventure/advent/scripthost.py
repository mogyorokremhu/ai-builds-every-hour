"""GameHost: connects the script interpreter's built-ins to the real game (task 12.2).

``has`` checks the player's inventory, ``at`` the current room, ``flag`` the world's flag sets
(event/daemon flags and dialogue flags), ``random`` rolls with a seedable ``random.Random``,
``move`` relocates an item to a room (or ``nowhere`` to remove it from play), ``give`` puts an item
straight into the inventory and ``add_score`` awards points.
"""
from __future__ import annotations

import random as _random

from .player import Player
from .world import World

NOWHERE = "nowhere"


class GameHost:
    def __init__(self, world: World, player: Player, rng: _random.Random | None = None) -> None:
        self.world = world
        self.player = player
        self.rng = rng or _random.Random()

    def has(self, item: str) -> bool:
        return self.player.carrying(item)

    def at(self, room: str) -> bool:
        return self.player.location == room

    def flag(self, name: str) -> bool:
        d = self.world.__dict__
        return name in d.get("flags_set", ()) or name in d.get("dialogue_flags", ())

    def random(self, n: int) -> int:
        return 0 if n <= 1 else self.rng.randrange(n)

    def move(self, item: str, room: str) -> None:
        self._forget(item)
        self.world.move_item(item, None if room == NOWHERE else room)

    def give(self, item: str) -> None:
        self.world.item(item)  # validates the id
        if not self.player.carrying(item):
            self._forget(item)
            self.player.inventory.append(item)
            self.world.move_item(item, None)

    def add_score(self, points: int) -> None:
        self.player.add_score(points)

    def _forget(self, item: str) -> None:
        if item in self.player.inventory:
            self.player.inventory.remove(item)
        if item in self.player.worn:
            self.player.worn.remove(item)
