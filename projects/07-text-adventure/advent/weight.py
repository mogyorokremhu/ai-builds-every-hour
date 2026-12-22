"""Carrying-capacity rules (task 4.4): a weight limit and the "too heavy" refusal."""
from __future__ import annotations

from .items import Item
from .verbs import Context


def remaining_capacity(ctx: Context) -> int | None:
    """Weight units the player can still carry, or None when there is no limit."""
    limit = ctx.player.max_weight
    if limit is None:
        return None
    return max(0, limit - ctx.player.carried_weight(ctx.world))


def weight_refusal(ctx: Context, item: Item) -> str:
    """Return a refusal message if taking `item` would overload the player, else ''."""
    room = remaining_capacity(ctx)
    if room is None or item.weight <= room:
        return ""
    if item.weight > ctx.player.max_weight:
        return f"The {item.name} is far too heavy for you to lift."
    return (f"You can't carry the {item.name} as well; you're already loaded down "
            f"(you can take {room} more).")
