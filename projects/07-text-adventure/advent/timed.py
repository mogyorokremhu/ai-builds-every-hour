"""Timed-puzzle helper (task 8.6).

A timed puzzle gives the player N turns to do something (flee the flooding cellar, defuse the bomb) before a
failure event fires. Built on `events`: `start_timer` queues the failure event plus optional countdown warnings,
`solve_timer` cancels everything and sets a success flag, `time_left` reports the turns remaining.
"""
from __future__ import annotations

from .clock import turn_count
from .events import cancel_event, pending_events, schedule_event
from .world import World


def _key(name: str) -> str:
    return f"timer:{name}"


def start_timer(world: World, name: str, turns: int, fail_text: str, fail_flag: str | None = None,
                room: str | None = None, warnings: dict[int, str] | None = None) -> int:
    """Start a countdown of `turns` turns; returns the absolute deadline turn.

    `warnings` maps turns-remaining -> message (e.g. {3: "Water reaches your knees."}); only values below
    `turns` are queued. Starting a timer with an existing name restarts it.
    """
    if turns < 1:
        raise ValueError("turns must be >= 1")
    solve_timer(world, name, flag=None)
    deadline = turn_count(world) + turns
    schedule_event(world, deadline, fail_text, room=room, flag=fail_flag, name=_key(name), priority=10)
    for left, text in (warnings or {}).items():
        if 0 < left < turns:
            schedule_event(world, deadline - left, text, room=room, name=_key(name), priority=5)
    return deadline


def solve_timer(world: World, name: str, flag: str | None = None) -> bool:
    """Stop a running timer (and its warnings); sets `flag` when given. Returns True if one was running."""
    n = cancel_event(world, _key(name))
    if n and flag:
        world.__dict__.setdefault("flags_set", set()).add(flag)
    return n > 0


def time_left(world: World, name: str) -> int | None:
    """Turns until the deadline, or None if the timer is not running."""
    evs = [e for e in pending_events(world) if e["name"] == _key(name)]
    if not evs:
        return None
    return max(e["at"] for e in evs) - turn_count(world)


def running_timers(world: World) -> dict[str, int]:
    """All running timers as {name: turns_left}."""
    names = {e["name"][len("timer:"):] for e in pending_events(world) if (e["name"] or "").startswith("timer:")}
    return {n: time_left(world, n) for n in sorted(names)}
