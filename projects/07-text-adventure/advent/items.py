"""Items: things the player can look at, take and carry."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Item:
    """An object in the world, found by its name or any alias."""

    id: str
    name: str
    description: str
    aliases: tuple[str, ...] = field(default_factory=tuple)
    portable: bool = True
    weight: int = 1

    def __post_init__(self) -> None:
        if self.weight < 0:
            raise ValueError("weight cannot be negative")
        self.aliases = tuple(a.lower() for a in self.aliases)

    def matches(self, word: str) -> bool:
        """True if `word` is this item's name (or last word of it) or an alias."""
        w = word.strip().lower()
        n = self.name.lower()
        return w == n or w in self.aliases or w == n.split()[-1]

    def examine(self) -> str:
        return self.description

    def listing(self) -> str:
        """Name with an indefinite article, e.g. 'a brass key'."""
        art = "an" if self.name[:1].lower() in "aeiou" else "a"
        return f"{art} {self.name}"
