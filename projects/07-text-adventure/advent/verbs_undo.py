"""undo command (task 9.5): take back the last command that changed the world. Importing registers it.

The dispatcher keeps one snapshot (`ctx.undo_state`) taken just before every command that actually
changed something; commands that change nothing (look, inventory, a refused move) never overwrite it.
Only ONE step can be undone: after `undo` the snapshot is cleared until the next real change.
"""
from __future__ import annotations

import json

from .parser import Command
from .savestate import loads
from .textwrap_utils import wrap
from .verbs import Context, registry


@registry.register("undo")
def undo(ctx: Context, cmd: Command) -> str:
    """Return to the state before the last command that changed the world."""
    if not ctx.undo_state:
        return "There is nothing to undo."
    text = ctx.undo_state
    try:
        loads(ctx.world, ctx.player, text)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        ctx.undo_state = ""
        return "The undo information is damaged; nothing was changed."
    ctx.undo_state = ""
    from .verbs_look import describe_room
    return wrap(f"Undone. You are back at move {ctx.player.moves}.") + "\n" + describe_room(ctx)
