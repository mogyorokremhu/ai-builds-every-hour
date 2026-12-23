"""Day/night cycle text (task 8.4). Importing registers the `sky` verb.

The clock (see clock.py) decides the period of the day: dawn, morning, afternoon, dusk or night.
`period_name(minutes)` maps minutes-since-midnight to a period. `set_outdoors(world, *room_ids)` marks rooms
where the sky is visible. `sky_text(world)` describes the sky now; `announce_period_change(world, room)` is called
by `Game.submit` and returns a line when the period just changed and the player is outdoors (indoors the
change is silent, but it is still remembered).
"""
from __future__ import annotations

from .clock import clock_minutes
from .verbs import Command, Context, registry
from .world import World

# (start minute, name) sorted by start; night wraps around midnight.
PERIODS = [(0, "night"), (5 * 60, "dawn"), (7 * 60, "morning"), (12 * 60, "afternoon"),
           (18 * 60, "dusk"), (20 * 60, "night")]

SKY = {
    "dawn": "The eastern sky is turning pale pink as the stars fade.",
    "morning": "A bright morning sky stretches overhead.",
    "afternoon": "The sun hangs high in a washed-out afternoon sky.",
    "dusk": "The sky glows orange and violet as the sun sinks.",
    "night": "Stars glitter in the dark night sky.",
}
CHANGE = {
    "dawn": "Dawn breaks; the first light creeps over the horizon.",
    "morning": "The morning sun climbs clear of the horizon.",
    "afternoon": "The day turns to afternoon.",
    "dusk": "The sun sets and dusk settles in.",
    "night": "Night falls; the world goes dark.",
}


def period_name(minutes: int) -> str:
    """Period of day for minutes since midnight."""
    minutes %= 24 * 60
    name = PERIODS[0][1]
    for start, n in PERIODS:
        if minutes >= start:
            name = n
    return name


def is_night(world: World) -> bool:
    return period_name(clock_minutes(world)) == "night"


def set_outdoors(world: World, *room_ids: str) -> None:
    """Mark rooms as open to the sky."""
    world.__dict__.setdefault("outdoor_rooms", set()).update(room_ids)


def is_outdoors(world: World, room_id: str) -> bool:
    return room_id in world.__dict__.get("outdoor_rooms", set())


def sky_text(world: World) -> str:
    return SKY[period_name(clock_minutes(world))]


def announce_period_change(world: World, room_id: str) -> list[str]:
    """Return a one-line list when the period changed since last call and the player is outdoors."""
    now = period_name(clock_minutes(world))
    last = world.__dict__.get("last_period")
    world.__dict__["last_period"] = now
    if last is None or last == now or not is_outdoors(world, room_id):
        return []
    return [CHANGE[now]]


@registry.register("sky")
def sky_verb(ctx: Context, cmd: Command) -> str:
    """Look at the sky (outdoors only)."""
    if not is_outdoors(ctx.world, ctx.player.location):
        return "You can't see the sky from in here."
    return sky_text(ctx.world)
