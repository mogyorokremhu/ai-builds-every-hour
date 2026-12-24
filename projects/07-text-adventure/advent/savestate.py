"""Serialize and restore the *dynamic* world state as JSON (task 9.1).

Only things that change during play are saved: the player, where items lie, visited rooms, revealed
exits, door/item flags, light-source fuel, the clock, scheduled events, daemons, actor positions and
the assorted flag sets. Static definitions (room text, item names ...) come from the world builder, so
`restore_state` is applied to a freshly built world of the same game.

    data = snapshot(world, player)      # plain dict, JSON-safe
    text = dumps(world, player)         # JSON string
    restore_state(world, player, data)  # or loads(world, player, text)
"""
from __future__ import annotations

import json
from typing import Any

from .model import Direction, Exit
from .player import Player
from .world import World

from .savemigrate import CURRENT_FORMAT, migrate

FORMAT_VERSION = CURRENT_FORMAT

# world.__dict__ keys holding JSON-friendly dynamic state: key -> kind
#   set: set of str, dict: plain dict, list: list of dicts (callables dropped), scalar: str/int/bool/None
_SIMPLE_KEYS = {
    "flags_set": "set", "dialogue_flags": "set", "actors_met": "set",
    "actor_location": "dict", "gifts_held": "dict", "dialogue_active": "dict",
    "clock_state": "dict", "last_period": "scalar", "player_dead": "scalar",
}
_LIST_KEYS = ("scheduled_events", "daemons")
_ITEM_ATTRS = ("is_open", "locked")


def _plain(value: Any) -> Any:
    """Copy a value into JSON-safe types (sets become sorted lists, callables become None)."""
    if callable(value):
        return None
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (set, frozenset)):
        return sorted(value)
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    return value


def snapshot(world: World, player: Player) -> dict:
    """Capture the dynamic state as a JSON-safe dict."""
    from .light import _sources  # local import: light needs verbs, which need world
    data: dict[str, Any] = {"format": FORMAT_VERSION, "meta": {"engine": "advent"}}
    data["player"] = {
        "location": player.location, "inventory": list(player.inventory), "score": player.score,
        "moves": player.moves, "max_score": player.max_score, "max_weight": player.max_weight,
        "worn": list(player.worn),
    }
    data["item_location"] = dict(world.item_location)
    data["visited"] = sorted(r.id for r in world.rooms.values() if r.visited)
    data["hidden_exits"] = {
        rid: sorted(d.value for d, ex in room.exits.items() if ex.hidden)
        for rid, room in world.rooms.items() if any(ex.hidden for ex in room.exits.values())}
    data["blocked"] = {f"{rid}:{d.value}": msg for (rid, d), msg in world.blocked.items()}
    data["auto_open"] = world.auto_open
    data["item_flags"] = {
        iid: {a: getattr(it, a) for a in _ITEM_ATTRS if hasattr(it, a)}
        for iid, it in world.items.items() if any(hasattr(it, a) for a in _ITEM_ATTRS)}
    data["light"] = {iid: {"fuel": s.fuel, "lit": s.lit} for iid, s in _sources(world).items()}
    extras: dict[str, Any] = {}
    for key, kind in _SIMPLE_KEYS.items():
        if key in world.__dict__:
            extras[key] = _plain(world.__dict__[key])
    for key in _LIST_KEYS:
        if key in world.__dict__:
            extras[key] = _plain(world.__dict__[key])
    data["extras"] = extras
    return data


def dumps(world: World, player: Player, indent: int | None = None) -> str:
    return json.dumps(snapshot(world, player), indent=indent, sort_keys=True)


def restore_state(world: World, player: Player, data: dict) -> None:
    """Apply a snapshot onto a freshly built world/player. Raises ValueError on bad data."""
    from .light import _sources
    data = migrate(data)  # upgrades old saves; raises ValueError for unknown or newer formats
    p = data["player"]
    for iid in p["inventory"]:
        world.item(iid)
    world.room(p["location"])
    player.location = p["location"]
    player.inventory[:] = p["inventory"]
    player.score, player.moves = p["score"], p["moves"]
    player.max_score, player.max_weight = p["max_score"], p["max_weight"]
    player.worn[:] = p["worn"]
    for iid, loc in data["item_location"].items():
        world.move_item(iid, loc)
    visited = set(data["visited"])
    for room in world.rooms.values():
        room.visited = room.id in visited
    hidden = {rid: set(ds) for rid, ds in data["hidden_exits"].items()}
    for rid, room in world.rooms.items():
        for d, ex in list(room.exits.items()):
            want = d.value in hidden.get(rid, ())
            if ex.hidden != want:
                room.exits[d] = Exit(ex.direction, ex.target, ex.description, ex.door, want)
    world.blocked.clear()
    for key, msg in data["blocked"].items():
        rid, _, dname = key.rpartition(":")
        world.blocked[(rid, Direction.parse(dname))] = msg
    world.auto_open = data["auto_open"]
    for iid, attrs in data["item_flags"].items():
        for a, v in attrs.items():
            setattr(world.item(iid), a, v)
    for iid, st in data["light"].items():
        src = _sources(world).get(iid)
        if src is not None:
            src.fuel, src.lit = st["fuel"], st["lit"]
    _restore_extras(world, data["extras"])


def _restore_extras(world: World, extras: dict) -> None:
    for key, kind in _SIMPLE_KEYS.items():
        if key not in extras:
            continue
        val = extras[key]
        if kind == "set":
            world.__dict__[key] = set(val)
        elif kind == "dict":
            cur = world.__dict__.setdefault(key, {})
            cur.clear()
            cur.update(val)
        else:
            world.__dict__[key] = val
    for key in _LIST_KEYS:
        if key not in extras:
            continue
        old = world.__dict__.get(key, [])
        new = []
        for i, entry in enumerate(extras[key]):
            entry = dict(entry)
            if entry.get("text") is None and i < len(old):
                entry["text"] = old[i].get("text")  # keep callables from the rebuilt world
            new.append(entry)
        world.__dict__[key] = new


def loads(world: World, player: Player, text: str) -> None:
    """Parse a JSON save string and apply it."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"save is not valid JSON: {exc}") from exc
    restore_state(world, player, data)
