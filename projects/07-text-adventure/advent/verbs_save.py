"""save / restore commands (task 9.2), built on savestate.py. Importing registers them.

`save` stores the current world state as JSON text in `ctx.saved`; `restore` loads it back into the
live world. Neither costs a game turn. A damaged save leaves the world untouched.
"""
from __future__ import annotations

import json

from .parser import Command
from .savestate import dumps, loads
from .textwrap_utils import wrap
from .verbs import Context, registry


@registry.register("save")
def save(ctx: Context, cmd: Command) -> str:
    """Remember the current game state."""
    ctx.saved = dumps(ctx.world, ctx.player)
    return wrap(f"Game saved at move {ctx.player.moves}.")


@registry.register("restore")
def restore(ctx: Context, cmd: Command) -> str:
    """Return to the last saved state."""
    if not ctx.saved:
        return "There is no saved game to restore."
    try:
        loads(ctx.world, ctx.player, ctx.saved)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        return "The saved game is damaged and could not be restored."
    from .verbs_look import describe_room
    return wrap(f"Game restored to move {ctx.player.moves}.") + "\n" + describe_room(ctx)
