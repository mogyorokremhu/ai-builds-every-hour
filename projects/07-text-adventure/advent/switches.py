"""Levers and switch networks (task 14.3).

A `Lever` sits in a room and has `positions` settings (2 = up/down toggle, more = a dial of
numbered notches). `pull`/`flip`/`throw lever` advances it to the next position (wrapping),
`adjust lever to 2` jumps straight there. Levers can be *linked*: moving one also moves others
(classic "pulling the red lever flips the blue one" puzzle). A `SwitchGate` watches a set of
lever positions; while the pattern matches, its door is unlocked, and unless it is `latching`
the door locks again when the pattern is broken. The first match pays a `scoring` award.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .doors import find_door
from .parser import Command
from .scoring import award
from .verbs import Context, registry


@dataclass
class Lever:
    """One lever: `links` maps other lever ids to how many notches they move with this one."""

    id: str
    name: str
    room: str
    positions: int = 2
    state: int = 0
    links: dict[str, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.positions < 2:
            raise ValueError("a lever needs at least 2 positions")
        if not 0 <= self.state < self.positions:
            raise ValueError("initial state out of range")


@dataclass
class SwitchGate:
    """Door that is open exactly while every lever in `pattern` is at its required position."""

    id: str
    room: str
    door: str
    pattern: dict[str, int]
    latching: bool = False
    open: bool = False


def _levers(world) -> dict[str, Lever]:
    return world.__dict__.setdefault("levers", {})


def _gates(world) -> dict[str, SwitchGate]:
    return world.__dict__.setdefault("switch_gates", {})


def add_lever(ctx: Context, lever: Lever) -> Lever:
    table = _levers(ctx.world)
    if lever.id in table:
        raise ValueError(f"lever {lever.id!r} already exists")
    table[lever.id] = lever
    return lever


def add_gate(ctx: Context, gate: SwitchGate) -> SwitchGate:
    table = _gates(ctx.world)
    if gate.id in table:
        raise ValueError(f"gate {gate.id!r} already exists")
    table[gate.id] = gate
    return gate


def position_label(lever: Lever) -> str:
    """'up'/'down' for a two-position lever, otherwise 'notch N' (1-based)."""
    if lever.positions == 2:
        return "down" if lever.state == 0 else "up"
    return f"notch {lever.state + 1} of {lever.positions}"


def find_lever(ctx: Context, phrase: str) -> Lever | None:
    words = phrase.lower().split()
    if not words:
        return None
    for lv in _levers(ctx.world).values():
        if lv.room == ctx.player.location and all(w in lv.name.lower().split() for w in words):
            return lv
    return None


def _move(world, lever: Lever, steps: int, seen: set[str]) -> None:
    """Advance `lever` and its linked levers (each lever moves at most once per action)."""
    if lever.id in seen:
        return
    seen.add(lever.id)
    lever.state = (lever.state + steps) % lever.positions
    for other_id, n in lever.links.items():
        other = _levers(world).get(other_id)
        if other is not None:
            _move(world, other, n, seen)


def _matches(world, gate: SwitchGate) -> bool:
    table = _levers(world)
    return all(lid in table and table[lid].state == want for lid, want in gate.pattern.items())


def _update_gates(ctx: Context) -> list[str]:
    """Open or close gate doors after a lever moved; return narration lines."""
    lines: list[str] = []
    for gate in _gates(ctx.world).values():
        ok = _matches(ctx.world, gate)
        door = find_door(ctx.world, gate.room, gate.door)
        if ok and not gate.open:
            gate.open = True
            if door is not None:
                door.locked = False
            lines.append(f"Somewhere a mechanism grinds. The {gate.door} unlocks.")
            bonus = award(ctx, gate.id)
            if bonus:
                lines.append(bonus)
        elif not ok and gate.open and not gate.latching:
            gate.open = False
            if door is not None:
                door.locked = True
                door.is_open = False
            lines.append(f"A heavy clunk. The {gate.door} locks again.")
    return lines


def operate(ctx: Context, lever: Lever, steps: int = 1) -> str:
    """Move a lever by `steps` notches and describe everything that happened."""
    _move(ctx.world, lever, steps, set())
    out = [f"You move the {lever.name}. It is now {position_label(lever)}."]
    out += _update_gates(ctx)
    return " ".join(out)


def set_lever(ctx: Context, lever: Lever, target: int) -> str:
    """Jump to 1-based notch `target` (or 'up'/'down' mapped by the caller)."""
    if not 1 <= target <= lever.positions:
        return f"The {lever.name} only has {lever.positions} positions."
    steps = (target - 1 - lever.state) % lever.positions
    if steps == 0:
        return f"The {lever.name} is already {position_label(lever)}."
    return operate(ctx, lever, steps)


def _pull(ctx: Context, cmd: Command) -> str:
    if not cmd.noun:
        return f"What do you want to {cmd.verb}?"
    lever = find_lever(ctx, cmd.noun)
    if lever is None:
        return f"You see no {cmd.noun} here to {cmd.verb}."
    return operate(ctx, lever)


for _verb in ("pull", "flip", "throw", "toggle"):
    registry.register(_verb)(_pull)


@registry.register("adjust")
def set_verb(ctx: Context, cmd: Command) -> str:
    """'adjust lever to 3', 'adjust lever up'."""
    if not cmd.noun:
        return "What do you want to set?"
    noun, dest = cmd.noun, cmd.indirect
    words = noun.split()
    if not dest and words[-1] in ("up", "down") or (not dest and words[-1].isdigit()):
        noun, dest = " ".join(words[:-1]), words[-1]
    lever = find_lever(ctx, noun)
    if lever is None:
        return f"You see no {noun} here to set."
    if dest == "up" and lever.positions == 2:
        return set_lever(ctx, lever, 2)
    if dest == "down" and lever.positions == 2:
        return set_lever(ctx, lever, 1)
    if dest.isdigit():
        return set_lever(ctx, lever, int(dest))
    return f"Adjust the {lever.name} to what?"


@registry.register("levers")
def levers_here(ctx: Context, cmd: Command) -> str:
    """List levers in the room with their positions."""
    here = [lv for lv in _levers(ctx.world).values() if lv.room == ctx.player.location]
    if not here:
        return "There are no levers here."
    return "\n".join(f"The {lv.name}: {position_label(lv)}." for lv in here)
