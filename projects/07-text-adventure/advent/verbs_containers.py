"""open / close / put X in Y / take X from Y handlers (task 4.2). Importing registers them.

Items inside a container are out of play in the World (location None); the
container's `contents` list is the source of truth for where they are.
"""
from __future__ import annotations

from .containers import Container
from .supporters import Supporter
from .errors import unknown_noun_message
from .item_lookup import find_visible
from .items import Item
from .parser import Command
from .verbs import Context, registry

IN_WORDS = ("in", "into", "inside")
FROM_WORDS = ("from", "out", "off")


def _is_container(item: Item | None) -> bool:
    return isinstance(item, Container)


def _find_in_container(ctx: Context, box: Container, phrase: str) -> Item | None:
    phrase = phrase.strip().lower()
    for cid in box.contents:
        it = ctx.world.item(cid)
        if phrase == it.name.lower() or phrase in it.aliases or it.matches(phrase):
            return it
    return None


def _locate_container(ctx: Context, phrase: str):
    """Return (container, error message)."""
    item = find_visible(ctx, phrase)
    if item is None:
        return None, unknown_noun_message(phrase)
    if not _is_container(item):
        return None, f"The {item.name} can't hold anything."
    return item, ""


def put_in(ctx: Context, item: Item, box: Container) -> str:
    """Move a carried item into `box`; returns the message."""
    if not ctx.player.carrying(item.id):
        if ctx.world.item_location.get(item.id) == ctx.player.location and item.portable:
            ctx.player.pick_up(ctx.world, item.id)  # implicit take, like classic parsers
        else:
            return f"You aren't carrying the {item.name}."
    ok, why = box.can_accept(item.id)
    if not ok:
        return why
    ctx.player.inventory.remove(item.id)
    box.add(item.id)
    return f"You put the {item.name} in the {box.name}."


def take_from(ctx: Context, item: Item, box: Container) -> str:
    """Move an item out of `box` into the inventory."""
    if not box.is_open:
        return f"The {box.name} is closed."
    from .weight import weight_refusal
    refusal = weight_refusal(ctx, item)
    if refusal:
        return refusal
    ctx.player.inventory.append(item.id)
    box.remove(item.id)
    return f"You take the {item.name} from the {box.name}."


@registry.register("open")
def open_(ctx: Context, cmd: Command) -> str:
    item = find_visible(ctx, cmd.noun)
    if item is None or not _is_container(item):
        from .doors import find_door, open_door
        door = find_door(ctx.world, ctx.player.location, cmd.noun)
        if door is not None:
            return open_door(door)
    if item is None:
        return unknown_noun_message(cmd.noun)
    if not _is_container(item):
        return f"You can't open the {item.name}."
    return item.open()


@registry.register("close")
def close(ctx: Context, cmd: Command) -> str:
    item = find_visible(ctx, cmd.noun)
    if item is None or not _is_container(item):
        from .doors import close_door, find_door
        door = find_door(ctx.world, ctx.player.location, cmd.noun)
        if door is not None:
            return close_door(door)
    if item is None:
        return unknown_noun_message(cmd.noun)
    if not _is_container(item):
        return f"You can't close the {item.name}."
    return item.close()


@registry.register("put")
def put(ctx: Context, cmd: Command) -> str:
    """'put key in box' / 'put key on table'. Other prepositions (under) are refused."""
    if cmd.prep in ("on", "onto", "upon"):
        from .verbs_supporters import put_on_command
        return put_on_command(ctx, cmd)
    if cmd.prep and cmd.prep not in IN_WORDS:
        return f"You can't put things {cmd.prep} that."
    item = find_visible(ctx, cmd.noun)
    if item is None:
        return unknown_noun_message(cmd.noun)
    box, err = _locate_container(ctx, cmd.indirect)
    if box is None:
        return err
    if box.id == item.id:
        return "You can't put something inside itself."
    return put_in(ctx, item, box)


def take_from_command(ctx: Context, cmd: Command) -> str:
    """Handler body for 'take X from Y' (called by the take verb)."""
    surface = find_visible(ctx, cmd.indirect)
    if isinstance(surface, Supporter):
        from .verbs_supporters import take_from_supporter
        return take_from_supporter(ctx, surface, cmd)
    box, err = _locate_container(ctx, cmd.indirect)
    if box is None:
        return err
    if not box.contents_visible:
        return f"The {box.name} is closed."
    item = _find_in_container(ctx, box, cmd.noun)
    if item is None:
        return f"There is no {cmd.noun} in the {box.name}."
    return take_from(ctx, item, box)
