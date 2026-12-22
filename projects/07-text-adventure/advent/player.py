"""Player state: location, inventory, score and move counter."""
from __future__ import annotations

from dataclasses import dataclass, field

from .world import World


@dataclass
class Player:
    """The adventurer. Holds ids only; items themselves live in the World."""

    location: str
    inventory: list[str] = field(default_factory=list)
    score: int = 0
    moves: int = 0
    max_score: int = 0
    max_weight: int | None = None  # None = unlimited carrying capacity
    worn: list[str] = field(default_factory=list)  # ids of worn items (also in inventory)

    def carrying(self, item_id: str) -> bool:
        return item_id in self.inventory

    def carried_weight(self, world: World) -> int:
        return sum(world.item(i).weight for i in self.inventory)

    def pick_up(self, world: World, item_id: str) -> None:
        """Move an item from the world into the inventory."""
        item = world.item(item_id)
        if not item.portable:
            raise ValueError(f"{item.name} cannot be carried")
        if self.carrying(item_id):
            raise ValueError(f"already carrying {item.name}")
        world.move_item(item_id, None)
        self.inventory.append(item_id)

    def drop(self, world: World, item_id: str) -> None:
        """Put a carried item down in the current room."""
        if not self.carrying(item_id):
            raise ValueError(f"not carrying {item_id}")
        if item_id in self.worn:
            raise ValueError("take it off first")
        self.inventory.remove(item_id)
        world.move_item(item_id, self.location)

    def move_to(self, room_id: str) -> None:
        self.location = room_id
        self.moves += 1

    def add_score(self, points: int) -> None:
        self.score += points

    def rank(self) -> str:
        """Title based on the fraction of max_score earned."""
        if self.max_score <= 0:
            return "Wanderer"
        pct = 100 * self.score / self.max_score
        for limit, title in ((100, "Master Adventurer"), (75, "Explorer"),
                             (40, "Delver"), (10, "Novice")):
            if pct >= limit:
                return title
        return "Wanderer"

    def status_line(self) -> str:
        return f"Score: {self.score}  Moves: {self.moves}  ({self.rank()})"
