"""Supporters: surfaces (tables, shelves) that hold items *on* them (task 4.3)."""
from __future__ import annotations

from dataclasses import dataclass, field

from .items import Item


@dataclass
class Supporter(Item):
    """An item with a top surface. Contents are always visible, never hidden by a lid.

    `capacity` is the maximum number of items that fit on it.
    """

    capacity: int = 3
    contents: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.capacity < 0:
            raise ValueError("capacity cannot be negative")

    @property
    def free_slots(self) -> int:
        return self.capacity - len(self.contents)

    def can_accept(self, item_id: str) -> tuple[bool, str]:
        if item_id == self.id:
            return False, "You can't put something on itself."
        if item_id in self.contents:
            return False, "It is already there."
        if self.free_slots <= 0:
            return False, f"There is no room left on the {self.name}."
        return True, ""

    def add(self, item_id: str) -> None:
        ok, why = self.can_accept(item_id)
        if not ok:
            raise ValueError(why)
        self.contents.append(item_id)

    def remove(self, item_id: str) -> None:
        if item_id not in self.contents:
            raise KeyError(item_id)
        self.contents.remove(item_id)

    def examine(self, lookup=None) -> str:
        text = self.description
        if not self.contents:
            return text
        names = []
        for cid in self.contents:
            it = lookup(cid) if lookup else None
            names.append(it.listing() if it else cid)
        if len(names) > 1:
            joined = ", ".join(names[:-1]) + " and " + names[-1]
        else:
            joined = names[0]
        return f"{text} On it you see {joined}."
