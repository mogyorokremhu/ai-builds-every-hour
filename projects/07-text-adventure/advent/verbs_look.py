"""look / examine handlers (task 3.2). Importing this module registers them."""
from __future__ import annotations

from .actors import find_actor_in, presence_line
from .darkness import DARK_TEXT, can_see
from .errors import unknown_noun_message
from .item_lookup import find_visible
from .model import Direction
from .nested import examine_nested
from .parser import Command
from .textwrap_utils import sentence_list, wrap
from .verbs import Context, registry


def describe_room(ctx: Context, full: bool = True) -> str:
    """Room text plus a 'You can see ...' line for loose items."""
    room = ctx.world.room(ctx.player.location)
    if not can_see(ctx.world, ctx.player):
        return DARK_TEXT
    text = room.describe(brief=not full)
    loose = [i.listing() for i in ctx.world.items_in(room.id)]
    if loose:
        text += "\n" + wrap("You can see " + sentence_list(loose) + " here.")
    who = presence_line(ctx.world, room.id)
    if who:
        text += "\n" + wrap(who)
    return text


@registry.register("look")
def look(ctx: Context, cmd: Command) -> str:
    """'look' describes the room; 'look north' shows the exit text; 'look at X' examines."""
    if not cmd.noun:
        return describe_room(ctx)
    if Direction.is_direction(cmd.noun):
        ex = ctx.world.room(ctx.player.location).exit_toward(Direction.parse(cmd.noun))
        if ex is None:
            return "You see nothing special that way."
        return ex.description or "You see nothing special that way."
    return examine(ctx, cmd)


@registry.register("examine")
def examine(ctx: Context, cmd: Command) -> str:
    """Show an item's description."""
    item = find_visible(ctx, cmd.noun)
    if item is None:
        actor = find_actor_in(ctx.world, ctx.player.location, cmd.noun)
        if actor is not None and can_see(ctx.world, ctx.player):
            return wrap(actor.description)
        return unknown_noun_message(cmd.noun)
    return wrap(examine_nested(item, ctx.world.item))
