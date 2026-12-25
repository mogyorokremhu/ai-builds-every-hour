"""Find items the player can see: in the current room or carried."""
from __future__ import annotations

from typing import TYPE_CHECKING

from .items import Item
from .nounmatch import rank_matches

if TYPE_CHECKING:  # pragma: no cover
    from .verbs import Context


def visible_items(ctx: "Context") -> list[Item]:
    """Carried items first, then items lying in the player's room."""
    from .darkness import can_see  # lazy: avoids an import cycle

    carried = [ctx.world.item(i) for i in ctx.player.inventory]
    if not can_see(ctx.world, ctx.player):
        return carried
    return carried + ctx.world.items_in(ctx.player.location)


def find_visible(ctx: "Context", phrase: str) -> Item | None:
    """Best match for a noun phrase ('brass key', 'key') among visible items."""
    phrase = phrase.strip().lower()
    if not phrase:
        return None
    items = visible_items(ctx)
    for it in items:  # exact name or alias first
        if phrase == it.name.lower() or phrase in it.aliases:
            return it
    for it in items:
        if it.matches(phrase) or it.name.lower().endswith(" " + phrase):
            return it
    ranked = rank_matches(items, phrase)  # adjectives in any order, partial names
    return ranked[0] if ranked else None
