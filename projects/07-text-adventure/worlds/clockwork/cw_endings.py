"""Endings for Clockwork Manor (task 16.5): Heir of Time, Caretaker and Seized.

Layers on `cw_timed.build_game()`:
* `wind cogsworth` (with the winding key in hand): +15 points, the butler ticks to life;
* `oil cogsworth` (with the oil can, once wound): +15 points, he is fully freed;
* `start clock` in the belfry with the escapement, mainspring and pendulum bob carried: +20 points,
  and the game ends at once. *Heir of Time* if Cogsworth-9 was wound AND oiled, otherwise *Caretaker*.
* If the midnight chime passes first (`seized` flag) the game ends with *Seized*.
`ending_of(world)` reports which ending fired.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cw_timed  # noqa: E402
from advent import scoring  # noqa: E402
from advent.parser import Command  # noqa: E402
from advent.scoring import rank_for  # noqa: E402
from advent.verbs import Context, registry  # noqa: E402

PARTS = ("escapement", "mainspring", "pendulum_bob")
PART_NAMES = {"escapement": "brass escapement", "mainspring": "tempered mainspring", "pendulum_bob": "pendulum bob"}
BUTLER_NOUNS = {"cogsworth", "cogsworth-9", "butler", "automaton", "cogsworth 9"}

AWARDS = {
    "wound": (15, "wound Cogsworth-9"),
    "oiled": (15, "oiled Cogsworth-9's joints"),
    "clock_started": (20, "restarted the great clock"),
}

TEXTS = {
    "heir_of_time": ("HEIR OF TIME. The pendulum swings, the escapement ticks and the whole house exhales. Below, "
                     "Cogsworth-9 glides up the stair, perfectly oiled, and bows. \"The manor is yours, "
                     "Master of the Hours.\" Every clock in Thorne Manor chimes the quarter, and for the "
                     "first time in thirty years they all agree."),
    "caretaker": ("CARETAKER. The clock ticks and the shutters unlatch, but the butler stands where you "
                  "left him, rigid mid-bow. You inherit the manor and a very quiet house; some evenings you "
                  "swear the brass figure in the foyer is waiting for someone to find the key."),
    "seized": ("SEIZED. BONG. The last chime dies and the gears lock with a sound like a closing fist. Doors, "
               "shutters and windows bolt themselves. The clock stays stopped at 11:47, and so, in time, "
               "do you."),
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def ending_of(world) -> str | None:
    """The id of the ending that has fired, or None while the game is still on."""
    return world.__dict__.get("ending")


def butler_freed(world) -> bool:
    """True once Cogsworth-9 has been both wound and oiled."""
    f = _flags(world)
    return "butler_wound" in f and "butler_oiled" in f


def _butler_here(ctx: Context, noun: str) -> str | None:
    """Error text if the noun is not the butler or he is not in the room, else None."""
    from advent import actors
    if noun not in BUTLER_NOUNS:
        return "You can't do that to that."
    if actors.actor_location(ctx.world, "cogsworth") != ctx.player.location:
        return "Cogsworth-9 is not here."
    return None


def _wind(ctx: Context, cmd: Command) -> str:
    noun = (cmd.noun or "").lower()
    if noun in ("clock", "grandfather clock"):
        return "The clock has no movement to wind yet. Try getting it started instead."
    err = _butler_here(ctx, noun)
    if err:
        return err
    w = ctx.world
    if "butler_wound" in _flags(w):
        return "Cogsworth-9 is already wound, ticking quietly."
    if not ctx.player.carrying("winding_key"):
        return "You need a winding key for that."
    _flags(w).add("butler_wound")
    bonus = scoring.award(ctx, "wound")
    return ("You fit the winding key between his shoulder blades and turn it twelve times. Cogsworth-9 shudders, "
            "straightens, and his eyes glow amber. Something in his elbows squeals. " + (bonus or "")).strip()


def _oil(ctx: Context, cmd: Command) -> str:
    err = _butler_here(ctx, (cmd.noun or "").lower())
    if err:
        return err
    w = ctx.world
    if "butler_wound" not in _flags(w):
        return "Cogsworth-9 is rigid and dead; oil would only drip onto the rug. Wind him first."
    if "butler_oiled" in _flags(w):
        return "His joints already gleam."
    if not ctx.player.carrying("oil_can"):
        return "You have nothing to oil him with."
    _flags(w).add("butler_oiled")
    bonus = scoring.award(ctx, "oiled")
    return ("You work the long spout into each of his joints. The squeals fade to a purr and Cogsworth-9 bows "
            "fluidly. \"Most obliged, sir. Might I suggest the belfry?\" " + (bonus or "")).strip()


def _start(ctx: Context, cmd: Command) -> str:
    noun = (cmd.noun or "").lower()
    if noun not in ("clock", "grandfather clock", "mechanism", "drive", "frame", "drive frame"):
        return "Start what? Perhaps the clock."
    p, w = ctx.player, ctx.world
    if p.location != "belfry":
        return "The drive frame is up in the belfry; that is where the clock must be started."
    missing = [PART_NAMES[i] for i in PARTS if not p.carrying(i)]
    if missing:
        return "The drive frame still needs: " + ", ".join(missing) + "."
    for iid in PARTS:
        p.inventory.remove(iid)
        w.item_location[iid] = "belfry_frame"
    _flags(w).add("clock_started")
    return ("You seat the escapement, hook the mainspring and hang the heavy bob. With a single push the "
            "pendulum swings. TICK. TOCK. The frame shivers into motion.")


def install(game) -> None:
    """Declare the endings' awards and register the verbs (idempotent)."""
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(game.ctx, aid, pts, text)
    if not registry.has("wind"):
        registry.register("wind")(_wind)
    if not registry.has("oil"):
        registry.register("oil", "lubricate")(_oil)
    if not registry.has("start"):
        registry.register("start")(_start)


def _finish(ctx: Context, ending: str) -> list[str]:
    ctx.world.__dict__["ending"] = ending
    ctx.quit_requested = True
    p = ctx.player
    return [TEXTS[ending], f"*** The end: {ending.replace('_', ' ').title()} ***",
            f"You scored {p.score} of {p.max_score} points, rank {rank_for(ctx)}."]


def check_ending(ctx: Context) -> list[str]:
    """Fire an ending if its condition holds; returns the closing lines (empty if none)."""
    w = ctx.world
    if ending_of(w):
        return []
    f = _flags(w)
    if "clock_started" in f:
        lines = []
        msg = scoring.award(ctx, "clock_started")
        if msg:
            lines.append(msg)
        return lines + _finish(ctx, "heir_of_time" if butler_freed(w) else "caretaker")
    if "seized" in f:
        return _finish(ctx, "seized")
    return []


class EndingGame(cw_timed.TimedGame):
    """Timed Clockwork game that also checks for endings after each command."""

    def submit(self, line: str) -> str:
        reply = super().submit(line)
        extra = check_ending(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> EndingGame:
    """Clockwork Manor with all puzzles, the midnight timer and the three endings."""
    game = cw_timed.build_game()
    game.__class__ = EndingGame
    install(game)
    return game
