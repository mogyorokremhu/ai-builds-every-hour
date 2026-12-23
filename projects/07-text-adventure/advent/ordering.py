"""Event queue ordering rules (task 8.5).

Rules, in order of precedence, for everything that fires on the same turn:
1. earlier due turn first (an event overdue from turn 2 beats one due on turn 3);
2. higher `priority` first (default 0; negative priorities fire last);
3. insertion order breaks remaining ties (Python's sort is stable).
`set_priority` re-ranks a queued event by name; `upcoming` lists the pending queue in firing order so authors can
check it; `limit_per_turn` caps visible lines per turn, carrying the overflow to the next turn.
"""
from __future__ import annotations

from .events import pending_events
from .world import World


def set_priority(world: World, name: str, priority: int) -> int:
    """Change priority of pending events with this name; returns how many changed."""
    n = 0
    for ev in pending_events(world):
        if ev["name"] == name:
            ev["priority"] = priority
            n += 1
    return n


def upcoming(world: World) -> list[tuple[int, int, str]]:
    """Pending events as (turn, priority, label) in the order they will fire."""
    evs = sorted(pending_events(world), key=lambda e: (e["at"], -e.get("priority", 0)))
    return [(e["at"], e.get("priority", 0), e["name"] or e["text"][:30]) for e in evs]


def limit_per_turn(world: World, lines: list[str], cap: int) -> list[str]:
    """Return at most `cap` lines now; extra lines are held and prepended on the next call."""
    if cap < 1:
        raise ValueError("cap must be >= 1")
    held: list[str] = world.__dict__.setdefault("held_lines", [])
    allv = held + lines
    out, held[:] = allv[:cap], allv[cap:]
    return out
