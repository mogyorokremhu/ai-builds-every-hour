"""Worn items (task 4.6): `Wearable` items occupy a body slot; wear/remove verbs."""
from __future__ import annotations

from dataclasses import dataclass

from .errors import unknown_noun_message
from .item_lookup import find_visible
from .items import Item
from .parser import Command
from .verbs import Context, registry

SLOTS = ("head", "body", "hands", "feet", "neck", "back")


@dataclass
class Wearable(Item):
    """An item that can be worn in one body slot."""

    slot: str = "body"

    def __post_init__(self) -> None:
        Item.__post_init__(self)
        if self.slot not in SLOTS:
            raise ValueError(f"unknown slot {self.slot!r}")


def worn_in_slot(ctx: Context, slot: str) -> Wearable | None:
    """The item currently worn in `slot`, if any."""
    for iid in ctx.player.worn:
        it = ctx.world.item(iid)
        if getattr(it, "slot", None) == slot:
            return it
    return None


def worn_summary(ctx: Context) -> str:
    """One line describing what the player wears ('' if nothing)."""
    names = [ctx.world.item(i).name for i in ctx.player.worn]
    return "You are wearing: " + ", ".join(names) + "." if names else ""


@registry.register("wear")
def wear(ctx: Context, cmd: Command) -> str:
    item = find_visible(ctx, cmd.noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    if not isinstance(item, Wearable):
        return f"You can't wear the {item.name}."
    if item.id in ctx.player.worn:
        return f"You're already wearing the {item.name}."
    if not ctx.player.carrying(item.id):
        if ctx.world.item_location.get(item.id) == ctx.player.location and item.portable:
            ctx.player.pick_up(ctx.world, item.id)
        else:
            return f"You aren't carrying the {item.name}."
    other = worn_in_slot(ctx, item.slot)
    if other is not None:
        return f"You're already wearing the {other.name} on your {item.slot}."
    ctx.player.worn.append(item.id)
    return f"You put on the {item.name}."


@registry.register("remove")
def remove(ctx: Context, cmd: Command) -> str:
    if cmd.noun.strip().lower() in ("all", "everything"):
        if not ctx.player.worn:
            return "You aren't wearing anything."
        names = [ctx.world.item(i).name for i in ctx.player.worn]
        ctx.player.worn.clear()
        return "You take off: " + ", ".join(names) + "."
    item = find_visible(ctx, cmd.noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    if item.id not in ctx.player.worn:
        return f"You aren't wearing the {item.name}."
    ctx.player.worn.remove(item.id)
    return f"You take off the {item.name}."
