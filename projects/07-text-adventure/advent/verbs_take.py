"""take / drop / inventory handlers (tasks 3.3-3.4). Importing registers them."""
from __future__ import annotations

from . import allexcept
from .errors import unknown_noun_message
from .item_lookup import find_visible
from .parser import Command
from .textwrap_utils import bullet_list, wrap
from .verbs import Context, registry
from .weight import weight_refusal

ALL_WORDS = ("all", "everything")


def _take_one(ctx: Context, item) -> str:
    if ctx.player.carrying(item.id):
        return f"You already have the {item.name}."
    if not item.portable:
        return f"The {item.name} is fixed in place."
    refusal = weight_refusal(ctx, item)
    if refusal:
        return refusal
    ctx.player.pick_up(ctx.world, item.id)
    return f"Taken: {item.name}."


@registry.register("take")
def take(ctx: Context, cmd: Command) -> str:
    """'take key' picks up one item; 'take all' picks up every portable loose item."""
    if cmd.prep == "from" and cmd.indirect:
        from .verbs_containers import take_from_command
        return take_from_command(ctx, cmd)
    noun = cmd.noun.strip().lower()
    excluded = allexcept.parse_all(noun)
    if excluded is not None:
        loose = [i for i in ctx.world.items_in(ctx.player.location) if i.portable]
        loose, unknown = allexcept.select(loose, excluded)
        if not loose:
            return "There is nothing here you can take."
        return allexcept.unknown_note(unknown) + "\n".join(f"{i.name}: {_take_one(ctx, i)}" for i in loose)
    item = find_visible(ctx, noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    return _take_one(ctx, item)


def _drop_one(ctx: Context, item) -> str:
    ctx.player.drop(ctx.world, item.id)
    return f"Dropped: {item.name}."


@registry.register("drop")
def drop(ctx: Context, cmd: Command) -> str:
    """'drop lamp' puts a carried item down; 'drop all' empties the inventory."""
    noun = cmd.noun.strip().lower()
    carried = [ctx.world.item(i) for i in ctx.player.inventory if i not in ctx.player.worn]
    excluded = allexcept.parse_all(noun)
    if excluded is not None:
        carried, unknown = allexcept.select(carried, excluded)
        if not carried:
            return "You aren't carrying anything you can drop."
        return allexcept.unknown_note(unknown) + "\n".join(f"{i.name}: {_drop_one(ctx, i)}" for i in carried)
    item = find_visible(ctx, noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    if not ctx.player.carrying(item.id):
        return f"You aren't carrying the {item.name}."
    if item.id in ctx.player.worn:
        return f"You're wearing the {item.name}; take it off first."
    return _drop_one(ctx, item)


@registry.register("inventory")
def inventory(ctx: Context, cmd: Command) -> str:
    """List carried items with the total weight."""
    carried = [ctx.world.item(i) for i in ctx.player.inventory]
    if not carried:
        return "You are empty-handed."
    lines = [i.listing() + (" (worn)" if i.id in ctx.player.worn else "") for i in carried]
    total = ctx.player.carried_weight(ctx.world)
    return "You are carrying:\n" + bullet_list(lines) + "\n" + wrap(f"(total weight: {total})")
