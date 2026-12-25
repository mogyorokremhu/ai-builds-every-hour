"""Timed events for Clockwork Manor (task 16.4).

Layers on `cw_puzzles.build_game()`:
* the midnight chime: a countdown with warnings; when it passes the mechanism seizes (`seized` flag);
* the boiler: put coal in the firebox and light it with the match; it burns for `BOILER_TURNS` turns;
* tempering: `temper steel` while the boiler burns turns the spring steel into the mainspring;
* the orrery drawer: a three-digit planetary code lock (clue on the globe's plaque) holding the pendulum bob.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cw_puzzles  # noqa: E402
from advent import codelocks, scoring  # noqa: E402
from advent.clock import turn_count  # noqa: E402
from advent.parser import Command  # noqa: E402
from advent.timed import start_timer, time_left  # noqa: E402
from advent.verbs import Context, registry  # noqa: E402

MIDNIGHT_TURNS = 80
BOILER_TURNS = 18
ORRERY_CODE = "312"
BOILER_NOUNS = {"boiler", "firebox", "fire", "fire door", "stove", "boiler fire door"}

AWARDS = {
    "boiler": (5, "lit the boiler"),
    "mainspring": (10, "tempered the mainspring in steam"),
    "orrery_drawer": (10, "aligned the planets"),
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def boiler_lit(world) -> bool:
    """True while the boiler fire is burning."""
    return time_left(world, "boiler") is not None


def midnight_left(world) -> int:
    """Turns until the midnight chime (0 once it has passed)."""
    return time_left(world, "midnight") or 0


def light_boiler(ctx: Context) -> str:
    """Light the stoked boiler; it burns for BOILER_TURNS turns."""
    w = ctx.world
    if ctx.player.location != "boiler":
        return "There is no fire to light here."
    if boiler_lit(w):
        return "The boiler is already roaring."
    box = w.items["boiler_stove"]
    if "coal" not in box.contents:
        return "The firebox has nothing to burn. Perhaps some coal, put inside?"
    if not ctx.player.carrying("match"):
        return "You have nothing to light it with."
    box.contents.remove("coal")  # burned
    _flags(w).add("boiler_stoked")
    start_timer(w, "boiler", BOILER_TURNS, "The boiler fire sputters and dies; the room cools.",
                fail_flag="boiler_cold",
                warnings={4: "The coal glows low in the firebox. The steam is thinning."})
    scoring.award(ctx, "boiler")
    return "You strike the match and the coal catches. Steam hisses in the pipes and the boiler begins to roar."


def temper(ctx: Context, cmd: Command) -> str:
    """'temper steel' in the boiler room while the fire burns makes the mainspring."""
    p, w = ctx.player, ctx.world
    if not cmd.noun or not w.item("spring_steel").matches(cmd.noun):
        return "What do you want to temper? Try the spring steel."
    if not p.carrying("spring_steel"):
        return "You aren't carrying any spring steel."
    if p.location != "boiler" or not boiler_lit(w):
        return "It needs the hot steam of a roaring boiler for that."
    p.inventory.remove("spring_steel")
    w.item_location["spring_steel"] = None
    p.inventory.append("mainspring")
    w.item_location["mainspring"] = None
    _flags(w).add("mainspring_made")
    bonus = scoring.award(ctx, "mainspring")
    return ("You hold the steel in the jet of steam until it blushes, then plunge it into the oil trough. "
            "It comes out supple and glossy: a tempered mainspring. " + bonus).strip()


@dataclass
class OrreryLock(codelocks.CodeLock):
    """Opens the orrery drawer and raises a flag once solved."""

    box: object = None
    world: object = None

    def __setattr__(self, name, value):
        object.__setattr__(self, name, value)
        if name == "solved" and value and self.box is not None:
            self.box.is_open = True
            _flags(self.world).add("orrery_open")


def _install_verbs() -> None:
    if getattr(registry._handlers["light"], "_clockwork", False):
        return
    prev = registry._handlers["light"]

    def light(ctx: Context, cmd: Command) -> str:
        if ctx.player.location == "boiler" and (cmd.noun or "").lower() in BOILER_NOUNS | {"coal"}:
            return light_boiler(ctx)
        return prev(ctx, cmd)

    light._clockwork = True  # type: ignore[attr-defined]
    registry._handlers["light"] = light
    registry.register("temper", "anneal")(temper)


def check_awards(ctx: Context) -> list[str]:
    w = ctx.world
    out = []
    if "orrery_open" in _flags(w):
        msg = scoring.award(ctx, "orrery_drawer")
        if msg:
            out.append(msg)
    return out


class TimedGame(cw_puzzles.ClockworkGame):
    """Clockwork game that also pays the orrery award."""

    def submit(self, line: str) -> str:
        reply = super().submit(line)
        extra = check_awards(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> TimedGame:
    """Clockwork Manor with the bookcase, levers, boiler, tempering, orrery and midnight timer."""
    base = cw_puzzles.build_game()
    game = base
    game.__class__ = TimedGame
    ctx, world = game.ctx, game.ctx.world
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(ctx, aid, pts, text)
    globe = world.items["orrery_globe"]
    globe.description += (" A brass plaque beneath the arms reads: 'Earth, then Mercury, then Venus: "
                          "the order of Evelyn's birthday sky.' The drawer dials are numbered 1 Mercury, 2 Venus, 3 Earth.")
    codelocks.add_lock(ctx, OrreryLock("orrery_drawer_lock", "drawer lock", "orrery", ORRERY_CODE,
                                       box=world.items["orrery_drawer"], world=world))
    world.items["orrery_drawer"].aliases = list(world.items["orrery_drawer"].aliases) + ["planetary lock"]
    world.move_item("mainspring", None)
    start_timer(world, "midnight", MIDNIGHT_TURNS,
                "BONG. The final chime of midnight shakes the house. Gears seize, shutters slam, and every door locks.",
                fail_flag="seized",
                warnings={40: "The great clock's weights groan: forty minutes to midnight.",
                          15: "Fifteen minutes. Somewhere in the walls, a ratchet starts to count down.",
                          5: "Five minutes! The floorboards judder as the mechanism strains."})
    _install_verbs()
    return game
