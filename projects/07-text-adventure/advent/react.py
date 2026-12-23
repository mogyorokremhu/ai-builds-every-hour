"""NPC reactions to player actions (task 7.6).

`set_reaction(world, actor_id, verb, reply, item_id=None, flag=None, once=False)` makes an actor comment when the
player uses a verb (any alias of it) in the same room, optionally only when the command mentions a given item.
`react_to(world, player_room, line)` returns the reply lines for the actors present; it is called from
`Game.submit` after each command. Rules are checked in the order they were added; each actor speaks at most
once per turn, and `once=True` rules fire a single time.
"""
from __future__ import annotations

from .actors import actors_in, get_actor
from .parser import ParseError
from .shortcuts import parse_normalized
from .verbs import registry
from .world import World


def _rules(world: World) -> list[dict]:
    return world.__dict__.setdefault("reaction_rules", [])


def set_reaction(world: World, actor_id: str, verb: str, reply: str, item_id: str | None = None,
                 flag: str | None = None, once: bool = False) -> None:
    """Register how `actor_id` reacts when the player does `verb` (optionally to `item_id`)."""
    get_actor(world, actor_id)
    if not registry.has(verb):
        raise ValueError(f"unknown verb: {verb}")
    if item_id is not None:
        world.item(item_id)
    _rules(world).append({"actor": actor_id, "verb": verb, "reply": reply, "item": item_id,
                          "flag": flag, "once": once, "fired": False})


def clear_reactions(world: World, actor_id: str | None = None) -> None:
    """Remove all reaction rules, or only those of one actor."""
    rules = _rules(world)
    rules[:] = [r for r in rules if actor_id is not None and r["actor"] != actor_id]


def same_verb(a: str, b: str) -> bool:
    """True when two verb words run the same handler (so aliases match)."""
    ha, hb = registry._handlers.get(a), registry._handlers.get(b)
    return a == b or (ha is not None and ha is hb)


def mentions_item(world: World, item_id: str, text: str) -> bool:
    """Does `text` name the item by its name or an alias?"""
    item = world.item(item_id)
    low = f" {text.lower()} "
    return any(f" {n.lower()} " in low for n in (item.name, *item.aliases))


def react_to(world: World, player_room: str, line: str) -> list[str]:
    """Lines of NPC reaction to the command `line`, for actors in `player_room`."""
    try:
        cmd = parse_normalized(line)
    except ParseError:
        return []
    text = f"{cmd.noun} {cmd.indirect}"
    present = {a.id: a for a in actors_in(world, player_room)}
    spoken: set[str] = set()
    out: list[str] = []
    for r in _rules(world):
        a = present.get(r["actor"])
        if a is None or a.id in spoken or (r["once"] and r["fired"]):
            continue
        if not same_verb(cmd.verb, r["verb"]):
            continue
        if r["item"] is not None and not mentions_item(world, r["item"], text):
            continue
        r["fired"] = True
        spoken.add(a.id)
        if r["flag"]:
            world.__dict__.setdefault("flags_set", set()).add(r["flag"])
        out.append(f"{a.name}: {r['reply']}")
    return out
