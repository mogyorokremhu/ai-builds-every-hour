"""Senses (task 6.3): `listen`, `smell` and `touch` work even in the dark.

Items can carry sense text registered with `set_sense` (e.g. a humming crystal, a smoky torch).
Without a noun, `listen`/`smell` report the room (room ambience set with `set_room_sense`, task 6.4; otherwise a
neutral default). `touch`/`feel` needs a noun and reaches carried items and items lying in
the room, light or not. Importing registers the verbs.
"""
from __future__ import annotations

from .errors import unknown_noun_message
from .items import Item
from .parser import Command
from .verbs import Context, registry
from .world import World

SENSES = ("listen", "smell", "touch")

DEFAULTS = {
    "listen": "You hear nothing unusual.",
    "smell": "You smell nothing unusual.",
    "touch": "You feel nothing unusual.",
}


def _table(world: World) -> dict[tuple[str, str], str]:
    return world.__dict__.setdefault("sense_text", {})


def set_sense(world: World, item_id: str, sense: str, text: str) -> None:
    """Attach `text` as what `sense` ('listen', 'smell' or 'touch') reports for an item."""
    if sense not in SENSES:
        raise ValueError(f"unknown sense: {sense!r}")
    world.item(item_id)  # raises KeyError for an unknown item
    _table(world)[(item_id, sense)] = text


def _room_table(world: World) -> dict[tuple[str, str], str]:
    return world.__dict__.setdefault("room_sense_text", {})


def set_room_sense(world: World, room_id: str, sense: str, text: str) -> None:
    """Attach ambient `text` for 'listen' or 'smell' to a room (task 6.4)."""
    if sense not in ("listen", "smell"):
        raise ValueError(f"rooms only support listen and smell, not {sense!r}")
    world.room(room_id)  # raises KeyError for an unknown room
    _room_table(world)[(room_id, sense)] = text


def room_sense_text(world: World, room_id: str, sense: str) -> str | None:
    return _room_table(world).get((room_id, sense))


def sense_text(world: World, item_id: str, sense: str) -> str | None:
    return _table(world).get((item_id, sense))


def reachable_item(ctx: Context, phrase: str) -> Item | None:
    """Carried or same-room item matching `phrase`; ignores darkness (you can feel in the dark)."""
    ids = list(ctx.player.inventory) + [i.id for i in ctx.world.items_in(ctx.player.location)]
    for iid in ids:
        it = ctx.world.item(iid)
        if it.matches(phrase):
            return it
    return None


def perceive(ctx: Context, sense: str, noun: str | None) -> str:
    """Answer one sense request, with or without a target."""
    if not noun:
        if sense == "touch":
            return "What do you want to touch?"
        return room_sense_text(ctx.world, ctx.player.location, sense) or DEFAULTS[sense]
    item = reachable_item(ctx, noun)
    if item is None:
        return unknown_noun_message(noun)
    text = sense_text(ctx.world, item.id, sense)
    if text:
        return text
    if sense == "touch":
        return f"You feel the {item.name}. Nothing special."
    return f"The {item.name} gives off nothing you can {sense} in particular."


@registry.register("listen", "hear")
def listen(ctx: Context, cmd: Command) -> str:
    return perceive(ctx, "listen", cmd.noun)


@registry.register("smell", "sniff")
def smell(ctx: Context, cmd: Command) -> str:
    return perceive(ctx, "smell", cmd.noun)


@registry.register("touch", "feel")
def touch(ctx: Context, cmd: Command) -> str:
    return perceive(ctx, "touch", cmd.noun)
