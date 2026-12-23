"""Giving and showing items to actors (task 7.4).

`give <item> to <actor>` / `give <actor> <item>` hands a carried item over; `show <item> to <actor>` lets the
actor look at it without taking it. Actors react through rules set with `set_gift(world, actor_id, item_id,
reply, accept=True, flag=None)` (accept=False means they hand it back) and `set_show(...)`. Without a rule an
actor politely refuses a gift and shrugs at a shown item. Accepted gifts move to the actor's pocket
(`gifts_held`), and a rule's optional `flag` is stored in `world.flags_set`. Registers `give`, `show` (+ `offer`, `hand`).
"""
from __future__ import annotations

import re

from .actors import Actor, find_actor_in
from .parser import Command
from .verbs import Context, registry
from .world import World

_ARTICLES = {"the", "a", "an", "my", "some"}


def _gift_rules(world: World) -> dict[tuple[str, str], tuple[str, bool, str | None]]:
    return world.__dict__.setdefault("gift_rules", {})


def _show_rules(world: World) -> dict[tuple[str, str], tuple[str, str | None]]:
    return world.__dict__.setdefault("show_rules", {})


def gifts_held(world: World, actor_id: str) -> list[str]:
    """Item ids an actor has been given, in order."""
    return world.__dict__.setdefault("gifts_held", {}).setdefault(actor_id, [])


def flags_set(world: World) -> set[str]:
    return world.__dict__.setdefault("flags_set", set())


def set_gift(world: World, actor_id: str, item_id: str, reply: str, accept: bool = True,
             flag: str | None = None) -> None:
    """Teach an actor how to react to being given `item_id`."""
    world.item(item_id)
    _gift_rules(world)[(actor_id, item_id)] = (reply, accept, flag)


def set_show(world: World, actor_id: str, item_id: str, reply: str, flag: str | None = None) -> None:
    """Teach an actor how to react to being shown `item_id`."""
    world.item(item_id)
    _show_rules(world)[(actor_id, item_id)] = (reply, flag)


def split_args(raw: str) -> tuple[str, str]:
    """Split a raw command into (item phrase, actor phrase); either may be ''.

    Handles 'give key to mara' and 'give mara the key' (actor first, no 'to').
    """
    words = [w for w in re.findall(r"[\w'-]+", raw.lower())][1:]
    words = [w for w in words if w not in _ARTICLES]
    if "to" in words:
        i = words.index("to")
        return " ".join(words[:i]), " ".join(words[i + 1:])
    return " ".join(words), ""


def _resolve(ctx: Context, cmd: Command):
    """Return (actor, item, error)."""
    from .darkness import can_see
    from .item_lookup import find_visible
    item_phrase, actor_phrase = split_args(cmd.raw or f"{cmd.verb} {cmd.noun}")
    verb = cmd.verb
    if not item_phrase:
        return None, None, f"{verb.capitalize()} what?"
    if not can_see(ctx.world, ctx.player):
        return None, None, "It is too dark to see anyone."
    actor = None
    if actor_phrase:
        actor = find_actor_in(ctx.world, ctx.player.location, actor_phrase.split()[-1])
    else:  # 'give mara key': the first word names the actor
        first, _, rest = item_phrase.partition(" ")
        actor = find_actor_in(ctx.world, ctx.player.location, first)
        if actor is not None:
            item_phrase = rest
    if actor is None:
        return None, None, f"{verb.capitalize()} it to whom?" if not actor_phrase else \
            f"You don't see anyone called '{actor_phrase}' here."
    if not item_phrase:
        return None, None, f"{verb.capitalize()} what to {actor.name}?"
    item = find_visible(ctx, item_phrase)
    if item is None or not ctx.player.carrying(item.id):
        return None, None, f"You aren't carrying any '{item_phrase}'."
    if item.id in ctx.player.worn:
        return None, None, f"You're wearing the {item.name}; take it off first."
    return actor, item, ""


@registry.register("give", "offer", "hand")
def give(ctx: Context, cmd: Command) -> str:
    actor, item, err = _resolve(ctx, cmd)
    if actor is None:
        return err
    rule = _gift_rules(ctx.world).get((actor.id, item.id))
    if rule is None:
        return f"{actor.name} politely declines the {item.name}."
    reply, accept, flag = rule
    if accept:
        ctx.player.inventory.remove(item.id)
        gifts_held(ctx.world, actor.id).append(item.id)
        if flag:
            flags_set(ctx.world).add(flag)
        return f"You give the {item.name} to {actor.name}.\n{reply}"
    return f"{actor.name} won't take the {item.name}.\n{reply}"


@registry.register("show", "display")
def show(ctx: Context, cmd: Command) -> str:
    actor, item, err = _resolve(ctx, cmd)
    if actor is None:
        return err
    rule = _show_rules(ctx.world).get((actor.id, item.id))
    if rule is None:
        return f"{actor.name} glances at the {item.name} and shrugs."
    reply, flag = rule
    if flag:
        flags_set(ctx.world).add(flag)
    return f"You show the {item.name} to {actor.name}.\n{reply}"
