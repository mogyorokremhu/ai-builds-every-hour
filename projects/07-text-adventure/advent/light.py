"""Light sources (task 6.1): lamps and torches that can be lit, put out and run out of fuel.

A light source is an ordinary Item registered with `add_light_source`. Fuel is a number of
turns; `None` means it never runs out (an electric lantern, say). Importing registers the
`light` and `extinguish` verbs.
"""
from __future__ import annotations

from dataclasses import dataclass

from .errors import unknown_noun_message
from .items import Item
from .parser import Command
from .player import Player
from .verbs import Context, registry
from .world import World


@dataclass
class LightSource:
    """State of one light-giving item."""

    item_id: str
    fuel: int | None = None  # turns left; None = unlimited
    lit: bool = False

    @property
    def empty(self) -> bool:
        return self.fuel is not None and self.fuel <= 0


def _sources(world: World) -> dict[str, LightSource]:
    return world.__dict__.setdefault("light_sources", {})


def add_light_source(world: World, item_id: str, fuel: int | None = None, lit: bool = False) -> LightSource:
    """Mark an existing item as a light source with `fuel` turns of burn time."""
    world.item(item_id)  # raises KeyError for an unknown item
    if fuel is not None and fuel < 0:
        raise ValueError("fuel cannot be negative")
    src = LightSource(item_id, fuel, lit and fuel != 0)
    _sources(world)[item_id] = src
    return src


def source_of(world: World, item_id: str) -> LightSource | None:
    return _sources(world).get(item_id)


def light_up(world: World, item: Item) -> str:
    """Light `item`; return the message."""
    src = source_of(world, item.id)
    if src is None:
        return f"You can't light the {item.name}."
    if src.lit:
        return f"The {item.name} is already lit."
    if src.empty:
        return f"The {item.name} has no fuel left."
    src.lit = True
    return f"You light the {item.name}. It gives off a steady glow."


def put_out(world: World, item: Item) -> str:
    """Extinguish `item`; return the message."""
    src = source_of(world, item.id)
    if src is None or not src.lit:
        return f"The {item.name} isn't lit."
    src.lit = False
    return f"You put out the {item.name}."


def lit_items(world: World, player: Player) -> list[Item]:
    """Lit light sources the player carries or that lie in the player's room."""
    here = {i.id for i in world.items_in(player.location)}
    ids = set(player.inventory) | here
    return [world.item(i) for i in sorted(ids) if (s := source_of(world, i)) and s.lit]


def has_light(world: World, player: Player) -> bool:
    """True if any lit source is carried or lying in the current room."""
    return bool(lit_items(world, player))


def _carried(ctx: Context, phrase: str) -> Item | None:
    for iid in ctx.player.inventory:
        it = ctx.world.item(iid)
        if it.matches(phrase):
            return it
    return None


def _handle(ctx: Context, cmd: Command, action) -> str:
    if not cmd.noun:
        return f"What do you want to {cmd.verb}?"
    item = _carried(ctx, cmd.noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    return action(ctx.world, item)


@registry.register("light")
def light(ctx: Context, cmd: Command) -> str:
    return _handle(ctx, cmd, light_up)


@registry.register("extinguish", "douse", "snuff")
def extinguish(ctx: Context, cmd: Command) -> str:
    return _handle(ctx, cmd, put_out)


LOW_FUEL_TURNS = 3


def burn_fuel(world: World, player: Player) -> list[str]:
    """Advance one turn (task 6.6): lit sources burn 1 fuel; return warning/out messages.

    Only sources the player carries or that lie in the player's room are reported on, but every
    lit source burns. Low fuel warns once when it reaches `LOW_FUEL_TURNS`; at 0 the light dies.
    """
    here = {i.id for i in world.items_in(player.location)} | set(player.inventory)
    msgs: list[str] = []
    for iid, src in sorted(_sources(world).items()):
        if not src.lit or src.fuel is None:
            continue
        src.fuel -= 1
        name = world.item(iid).name
        seen = iid in here
        if src.fuel <= 0:
            src.fuel = 0
            src.lit = False
            if seen:
                msgs.append(f"The {name} flickers and goes out. It has run out of fuel.")
        elif src.fuel == LOW_FUEL_TURNS and seen:
            msgs.append(f"The {name} is burning low.")
    return msgs
