"""Scheduled events (task 8.2).

`schedule_event(world, at_turn, text, room=None, flag=None, name=None)` queues a one-shot event that fires when
the turn counter reaches `at_turn` (use `schedule_in` for "N turns from now"). `room` limits the message to a
player standing in that room (the event still fires and sets its flag). `fire_due(world, player_room)` returns
the message lines for every event that became due; `Game.submit` calls it after the clock advances.
"""
from __future__ import annotations

from .clock import turn_count
from .world import World


def _queue(world: World) -> list[dict]:
    return world.__dict__.setdefault("scheduled_events", [])


def schedule_event(world: World, at_turn: int, text: str, room: str | None = None,
                   flag: str | None = None, name: str | None = None, priority: int = 0) -> dict:
    """Queue a one-shot event for an absolute turn number (higher priority fires first within a turn)."""
    if at_turn < 0:
        raise ValueError("at_turn must be >= 0")
    ev = {"at": at_turn, "text": text, "room": room, "flag": flag, "name": name, "done": False, "priority": priority}
    _queue(world).append(ev)
    return ev


def schedule_in(world: World, delay: int, text: str, **kw) -> dict:
    """Queue an event `delay` turns after the current turn."""
    if delay < 1:
        raise ValueError("delay must be >= 1")
    return schedule_event(world, turn_count(world) + delay, text, **kw)


def cancel_event(world: World, name: str) -> int:
    """Remove pending events with this name; returns how many were cancelled."""
    q = _queue(world)
    before = len(q)
    q[:] = [e for e in q if e["name"] != name or e["done"]]
    return before - len(q)


def pending_events(world: World) -> list[dict]:
    return [e for e in _queue(world) if not e["done"]]


def fire_due(world: World, player_room: str) -> list[str]:
    """Fire every event whose turn has come, earliest first; returns the visible messages."""
    now = turn_count(world)
    lines: list[str] = []
    for ev in sorted((e for e in _queue(world) if not e["done"] and e["at"] <= now), key=lambda e: (e["at"], -e.get("priority", 0))):
        ev["done"] = True
        if ev["flag"]:
            world.__dict__.setdefault("flags_set", set()).add(ev["flag"])
        if ev["room"] is None or ev["room"] == player_room:
            lines.append(ev["text"])
    return lines
