"""Container items: things that hold other items, with open/closed state and capacity."""
from __future__ import annotations

from dataclasses import dataclass, field

from .items import Item


@dataclass
class Container(Item):
    """An item that can hold other items (by id).

    `capacity` is the maximum number of items it holds. A container that is
    `openable` can be opened and closed; a closed one hides its contents.
    Transparent containers (glass jars) show contents even when closed.
    """

    capacity: int = 5
    openable: bool = True
    is_open: bool = False
    transparent: bool = False
    contents: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.capacity < 0:
            raise ValueError("capacity cannot be negative")
        if not self.openable:
            self.is_open = True

    # -- state -----------------------------------------------------------
    def open(self) -> str:
        """Open the container; returns a status message."""
        if not self.openable:
            return f"The {self.name} has no lid to open."
        if self.is_open:
            return f"The {self.name} is already open."
        self.is_open = True
        return f"You open the {self.name}."

    def close(self) -> str:
        """Close the container; returns a status message."""
        if not self.openable:
            return f"The {self.name} cannot be closed."
        if not self.is_open:
            return f"The {self.name} is already closed."
        self.is_open = False
        return f"You close the {self.name}."

    @property
    def contents_visible(self) -> bool:
        return self.is_open or self.transparent

    @property
    def free_slots(self) -> int:
        return self.capacity - len(self.contents)

    # -- contents --------------------------------------------------------
    def can_accept(self, item_id: str) -> tuple[bool, str]:
        """Check whether `item_id` may be put inside; returns (ok, reason)."""
        if item_id == self.id:
            return False, "You can't put something inside itself."
        if not self.is_open:
            return False, f"The {self.name} is closed."
        if item_id in self.contents:
            return False, "It is already in there."
        if self.free_slots <= 0:
            return False, f"The {self.name} is full."
        return True, ""

    def add(self, item_id: str) -> None:
        ok, why = self.can_accept(item_id)
        if not ok:
            raise ValueError(why)
        self.contents.append(item_id)

    def remove(self, item_id: str) -> None:
        if item_id not in self.contents:
            raise KeyError(item_id)
        if not self.is_open:
            raise ValueError(f"The {self.name} is closed.")
        self.contents.remove(item_id)

    def state_text(self) -> str:
        if not self.openable:
            return "open"
        return "open" if self.is_open else "closed"

    def examine(self, lookup=None) -> str:
        """Description plus state and (if visible) contents.

        `lookup` maps an item id to an Item; without it ids are shown raw.
        """
        text = f"{self.description} It is {self.state_text()}."
        if not self.contents_visible:
            return text
        if not self.contents:
            return text + " It is empty."
        names = []
        for cid in self.contents:
            it = lookup(cid) if lookup else None
            names.append(it.listing() if it else cid)
        return text + " It contains " + _join(names) + "."


def _join(names: list[str]) -> str:
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]
