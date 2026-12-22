"""put X on Y (and take X from/off Y) for supporters (task 4.3). Importing registers nothing
new: `put` and `take` in verbs_containers / verbs_take delegate here for 'on'/'off'."""
from __future__ import annotations

from .errors import unknown_noun_message
from .item_lookup import find_visible
from .items import Item
from .parser import Command
from .supporters import Supporter
from .verbs import Context

ON_WORDS = ("on", "onto", "upon")


def _locate_supporter(ctx: Context, phrase: str):
    item = find_visible(ctx, phrase)
    if item is None:
        return None, unknown_noun_message(phrase)
    if not isinstance(item, Supporter):
        return None, f"You can't put things on the {item.name}."
    return item, ""


def put_on_command(ctx: Context, cmd: Command) -> str:
    """Handler body for 'put X on Y' (called by the put verb)."""
    item = find_visible(ctx, cmd.noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    surface, err = _locate_supporter(ctx, cmd.indirect)
    if surface is None:
        return err
    if surface.id == item.id:
        return "You can't put something on itself."
    if not ctx.player.carrying(item.id):
        if ctx.world.item_location.get(item.id) == ctx.player.location and item.portable:
            ctx.player.pick_up(ctx.world, item.id)
        else:
            return f"You aren't carrying the {item.name}."
    ok, why = surface.can_accept(item.id)
    if not ok:
        return why
    ctx.player.inventory.remove(item.id)
    surface.add(item.id)
    return f"You put the {item.name} on the {surface.name}."


def find_on(ctx: Context, surface: Supporter, phrase: str) -> Item | None:
    phrase = phrase.strip().lower()
    for cid in surface.contents:
        it = ctx.world.item(cid)
        if phrase == it.name.lower() or phrase in it.aliases or it.matches(phrase):
            return it
    return None


def take_from_supporter(ctx: Context, surface: Supporter, cmd: Command) -> str:
    item = find_on(ctx, surface, cmd.noun)
    if item is None:
        return f"There is no {cmd.noun} on the {surface.name}."
    from .weight import weight_refusal
    refusal = weight_refusal(ctx, item)
    if refusal:
        return refusal
    ctx.player.inventory.append(item.id)
    surface.remove(item.id)
    return f"You take the {item.name} from the {surface.name}."
