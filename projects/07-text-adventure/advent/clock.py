"""Turn counter and in-game clock (task 8.1). Importing registers the `time` / `turns` verbs.

`Game.submit` calls `advance(world)` once per real command. The clock is derived from the turn
count: `configure_clock(world, start="08:00", minutes_per_turn=5)` sets where the day begins and how
many in-game minutes one turn takes. `clock_minutes` returns minutes since midnight (wrapping at
24h), `format_time` renders "8:05 am", and `day_number` counts days from 1.
"""
from __future__ import annotations

from .verbs import Command, Context, registry
from .world import World

MINUTES_PER_DAY = 24 * 60


def _state(world: World) -> dict:
    return world.__dict__.setdefault("clock_state", {"turns": 0, "start": 8 * 60, "per_turn": 5})


def parse_hhmm(text: str) -> int:
    """'07:30' -> 450 minutes since midnight."""
    try:
        h, m = text.split(":")
        hh, mm = int(h), int(m)
    except ValueError as exc:
        raise ValueError(f"bad time: {text!r}") from exc
    if not (0 <= hh < 24 and 0 <= mm < 60):
        raise ValueError(f"bad time: {text!r}")
    return hh * 60 + mm


def configure_clock(world: World, start: str = "08:00", minutes_per_turn: int = 5) -> None:
    """Set the time of day at turn 0 and the minutes each turn takes."""
    if minutes_per_turn < 1:
        raise ValueError("minutes_per_turn must be >= 1")
    st = _state(world)
    st["start"] = parse_hhmm(start)
    st["per_turn"] = minutes_per_turn


def advance(world: World, turns: int = 1) -> int:
    """Add turns to the counter; returns the new total."""
    st = _state(world)
    st["turns"] += turns
    return st["turns"]


def turn_count(world: World) -> int:
    return _state(world)["turns"]


def elapsed_minutes(world: World) -> int:
    st = _state(world)
    return st["turns"] * st["per_turn"]


def clock_minutes(world: World) -> int:
    """Minutes since midnight of the current in-game day."""
    return (_state(world)["start"] + elapsed_minutes(world)) % MINUTES_PER_DAY


def day_number(world: World) -> int:
    st = _state(world)
    return (st["start"] + elapsed_minutes(world)) // MINUTES_PER_DAY + 1


def format_time(minutes: int) -> str:
    """450 -> '7:30 am'; 0 -> '12:00 am'; 720 -> '12:00 pm'."""
    minutes %= MINUTES_PER_DAY
    h, m = divmod(minutes, 60)
    suffix = "am" if h < 12 else "pm"
    h12 = h % 12 or 12
    return f"{h12}:{m:02d} {suffix}"


@registry.register("time")
def time_verb(ctx: Context, cmd: Command) -> str:
    """Tell the player the in-game time and day."""
    w = ctx.world
    return f"It is {format_time(clock_minutes(w))} on day {day_number(w)}."


@registry.register("turns")
def turns_verb(ctx: Context, cmd: Command) -> str:
    """Tell the player how many turns have passed."""
    n = turn_count(ctx.world)
    return f"You have taken {n} turn{'s' if n != 1 else ''}."
