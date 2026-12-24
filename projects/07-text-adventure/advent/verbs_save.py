"""save / restore commands (tasks 9.2, 9.3), built on savestate.py. Importing registers them.

`save` stores the current world state as JSON text in `ctx.saved`; `restore` loads it back into the
live world. With a slot name (`save door`, `restore door`) the state goes into `ctx.slots` instead,
and `saves` lists every slot. None of them costs a game turn. A damaged save leaves the world untouched.
"""
from __future__ import annotations

import json

from .parser import Command
from .savemigrate import describe_version
from .savestate import FORMAT_VERSION, dumps, loads
from .textwrap_utils import wrap
from .verbs import Context, registry


def _slot_name(cmd: Command) -> str:
    """Normalized slot name from the command noun ('' means the default slot)."""
    return " ".join(cmd.noun.lower().split())[:20]


@registry.register("save")
def save(ctx: Context, cmd: Command) -> str:
    """Remember the current game state, optionally in a named slot."""
    text = dumps(ctx.world, ctx.player)
    name = _slot_name(cmd)
    if not name:
        ctx.saved = text
        return wrap(f"Game saved at move {ctx.player.moves}.")
    ctx.slots[name] = text
    return wrap(f"Game saved in slot '{name}' at move {ctx.player.moves}.")


@registry.register("restore")
def restore(ctx: Context, cmd: Command) -> str:
    """Return to the last saved state (or to a named slot)."""
    name = _slot_name(cmd)
    if name:
        text = ctx.slots.get(name, "")
        if not text:
            return f"There is no slot called '{name}'. Try 'saves'."
    else:
        text = ctx.saved
        if not text:
            return "There is no saved game to restore."
    try:
        loads(ctx.world, ctx.player, text)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        return "The saved game is damaged and could not be restored."
    from .verbs_look import describe_room
    return wrap(f"Game restored to move {ctx.player.moves}.") + "\n" + describe_room(ctx)


@registry.register("saves")
def saves(ctx: Context, cmd: Command) -> str:
    """List the default save and all named slots with the move each was made at."""
    entries: list[tuple[str, str]] = []
    if ctx.saved:
        entries.append(("(default)", ctx.saved))
    entries += sorted(ctx.slots.items())
    if not entries:
        return "You have no saved games."
    lines = ["Saved games:"]
    for name, text in entries:
        try:
            data = json.loads(text)
            moves = data["player"]["moves"]
            note = "" if data.get("format") == FORMAT_VERSION else f" [{describe_version(data)}]"
            lines.append(f"  {name} - move {moves}{note}")
        except (ValueError, KeyError, TypeError):
            lines.append(f"  {name} - damaged")
    return "\n".join(lines)
