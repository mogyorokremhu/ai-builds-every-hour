"""Grue-style darkness danger (task 6.5).

Call `enable_grue(world)` to turn the rule on. Stepping into a dark room without light only
earns a warning; stepping from one lightless dark room into another is fatal: the player is
eaten and the game ends (`ctx.quit_requested`). Walking back to a lit place resets the danger.
"""
from __future__ import annotations

from .darkness import can_see
from .verbs import Context
from .world import World

WARNING = "It is pitch dark. You are likely to be eaten by a grue."
DEATH = "Oh no! You have walked into the slavering fangs of a lurking grue!\n*** You have died ***"


def enable_grue(world: World, enabled: bool = True) -> None:
    world.__dict__["grue_enabled"] = enabled


def grue_enabled(world: World) -> bool:
    return bool(world.__dict__.get("grue_enabled", False))


def is_dead(world: World) -> bool:
    return bool(world.__dict__.get("player_dead", False))


def after_move(ctx: Context, was_dark: bool, text: str) -> str:
    """Apply the grue rule after a successful move; returns the (possibly changed) output."""
    if not grue_enabled(ctx.world) or can_see(ctx.world, ctx.player):
        return text
    if was_dark:
        ctx.world.__dict__["player_dead"] = True
        ctx.quit_requested = True
        return DEATH
    return text + "\n" + WARNING
