"""Recurring daemons (task 8.3).

`add_daemon(world, every, text, room=None, flag=None, name=None, start=None, limit=None)` registers an event that
repeats every `every` turns. The first firing is at `start` (default: current turn + every). `limit` caps the
number of firings. `room` limits the message to a player in that room (the flag is still set). `text` may be a
string or a callable `(world, firing_number) -> str | None` for varying output. `fire_daemons` is called by
`Game.submit` after scheduled events.
"""
from __future__ import annotations

from typing import Callable, Union

from .clock import turn_count
from .world import World

Text = Union[str, Callable[[World, int], "str | None"]]


def _daemons(world: World) -> list[dict]:
    return world.__dict__.setdefault("daemons", [])


def add_daemon(world: World, every: int, text: Text, room: str | None = None, flag: str | None = None,
               name: str | None = None, start: int | None = None, limit: int | None = None) -> dict:
    """Register a repeating event."""
    if every < 1:
        raise ValueError("every must be >= 1")
    if limit is not None and limit < 1:
        raise ValueError("limit must be >= 1")
    d = {"every": every, "text": text, "room": room, "flag": flag, "name": name,
         "next": turn_count(world) + every if start is None else start,
         "limit": limit, "count": 0, "active": True}
    _daemons(world).append(d)
    return d


def stop_daemon(world: World, name: str) -> int:
    """Deactivate daemons with this name; returns how many were stopped."""
    n = 0
    for d in _daemons(world):
        if d["name"] == name and d["active"]:
            d["active"] = False
            n += 1
    return n


def active_daemons(world: World) -> list[dict]:
    return [d for d in _daemons(world) if d["active"]]


def fire_daemons(world: World, player_room: str) -> list[str]:
    """Fire every daemon that is due (missed intervals fire once, then re-anchor); returns visible lines."""
    now = turn_count(world)
    lines: list[str] = []
    for d in _daemons(world):
        if not d["active"] or d["next"] > now:
            continue
        d["count"] += 1
        d["next"] = now + d["every"]
        if d["flag"]:
            world.__dict__.setdefault("flags_set", set()).add(d["flag"])
        msg = d["text"](world, d["count"]) if callable(d["text"]) else d["text"]
        if msg and (d["room"] is None or d["room"] == player_room):
            lines.append(msg)
        if d["limit"] is not None and d["count"] >= d["limit"]:
            d["active"] = False
    return lines
