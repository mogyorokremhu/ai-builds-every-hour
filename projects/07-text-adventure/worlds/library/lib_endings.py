"""Endings for the Sunken Library (task 17.5): Keeper of Tides, Salvager and Drowned.

Layers on `lib_npcs.build_game()`:
* **Rising water.** Every command spent in the lower rooms (lower stacks, reading pool, sunken vault)
  adds one to a tide counter. Ringing the bell (`ring bell`, `pull rope`; intercepted by the game so other adventures' verbs are untouched) in the belltower once buys
  `BELL_BONUS` extra turns (+10 points). At `limit - 5` the water is heard rising; at the limit the
  atrium floods around you and the game ends with *Drowned*.
* Taking the Codex of Tides pays +20 points.
* `give codex to ferryman` at the shore pays him, +30 points, and ends the game: *Keeper of Tides* if
  Ysolde was put to rest (`ysolde_rest`), otherwise *Salvager*. Ysolde's rest is worth +15 points.
Max score is 100. `ending_of(world)` reports which ending fired.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_npcs  # noqa: E402
from advent import gifts, scoring  # noqa: E402
from advent.scoring import rank_for  # noqa: E402
from advent.verbs import Context  # noqa: E402

LOWER_ROOMS = ("stacks_lower", "reading_pool", "sunken_vault")
BASE_LIMIT = 40
BELL_BONUS = 25
WARNING_LEAD = 5

AWARDS = {
    "bell": (10, "rang the bell and slowed the water"),
    "codex_taken": (20, "recovered the Codex of Tides"),
    "ysolde_rest": (15, "returned Ysolde's overdue book"),
    "ferry_paid": (30, "paid the Ferryman with the Codex"),
}

TEXTS = {
    "keeper_of_tides": ("KEEPER OF TIDES. The Ferryman takes the Codex, and the black water goes still as glass. "
                        "Up on the drowned steps Ysolde lifts one hand, her fine forgiven at last, and fades "
                        "into the mist like a book closing. The river forgets its grudge. By morning the atrium "
                        "has drained and the first dry page turns by itself."),
    "salvager": ("SALVAGER. The Ferryman takes the Codex and poles you into the dawn. The river calms, but "
                 "behind you a grey figure stands on the jetty, an overdue book still on her mind. You sell the "
                 "Codex for a good price and never quite sleep through a rainy night again."),
    "drowned": ("DROWNED. The water that was ankle-deep is suddenly everywhere. It takes the stacks, the steps "
                "and the last of your light. Somewhere above, a bell stays silent, and a ghost murmurs, "
                "\"Mind the books.\""),
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def ending_of(world) -> str | None:
    """The id of the ending that has fired, or None while the game is still on."""
    return world.__dict__.get("ending")


def _tide(world) -> dict:
    return world.__dict__.setdefault("tide_state", {"turns": 0, "bonus": 0, "warned": False})


def tide_turns(world) -> int:
    """Turns spent in the lower rooms so far."""
    return _tide(world)["turns"]


def tide_limit(world) -> int:
    """Total lower-room turns allowed before the water wins (grows when the bell rings)."""
    return BASE_LIMIT + _tide(world)["bonus"]


def turns_left(world) -> int:
    return max(0, tide_limit(world) - tide_turns(world))


RING_WORDS = ("ring", "toll", "pull")
BELL_NOUNS = ("bell", "rope", "bell rope", "the bell", "the rope")


def bell_command(line: str) -> bool:
    """True if the input is a bell-ringing command (handled by the game, not the global verb registry)."""
    words = line.lower().split()
    return len(words) >= 2 and words[0] in RING_WORDS and " ".join(words[1:]) in BELL_NOUNS


def _ring(ctx: Context) -> str:
    if ctx.player.location != "belltower":
        return "There is no bell here to ring."
    st = _tide(ctx.world)
    if "bell_rung" in _flags(ctx.world):
        return "The bell booms again, but the water has heard it already."
    _flags(ctx.world).add("bell_rung")
    st["bonus"] += BELL_BONUS
    bonus = scoring.award(ctx, "bell")
    return ("You haul the frayed rope. The bronze bell tolls across the drowned halls, and far below the "
            "water sighs and slows. " + (bonus or "")).strip()


def install(game) -> None:
    """Declare awards, give the Ferryman his payment rule (idempotent)."""
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(game.ctx, aid, pts, text)
    gifts.set_gift(game.ctx.world, "ferryman", "codex",
                   "The gloved hand closes over the Codex. The pole dips, once.", flag="ferry_paid")


def check_ending(ctx: Context) -> list[str]:
    """Advance the tide, pay awards and fire an ending if one is due; returns extra lines."""
    w, p = ctx.world, ctx.player
    if ending_of(w):
        return []
    out: list[str] = []
    f = _flags(w)
    if p.carrying("codex"):
        out.append(scoring.award(ctx, "codex_taken"))
    if "ysolde_rest" in f:
        out.append(scoring.award(ctx, "ysolde_rest"))
    if "ferry_paid" in f:
        out.append(scoring.award(ctx, "ferry_paid"))
        return [m for m in out if m] + _finish(ctx, "keeper_of_tides" if "ysolde_rest" in f else "salvager")
    st = _tide(w)
    if p.location in LOWER_ROOMS:
        st["turns"] += 1
        if turns_left(w) == 0:
            return [m for m in out if m] + _finish(ctx, "drowned")
        if turns_left(w) <= WARNING_LEAD and not st["warned"]:
            st["warned"] = True
            out.append("Somewhere above, water begins to pour down the stairwell. You have only moments left.")
    elif st["warned"] and turns_left(w) > WARNING_LEAD:
        st["warned"] = False
    return [m for m in out if m]


def _finish(ctx: Context, ending: str) -> list[str]:
    ctx.world.__dict__["ending"] = ending
    ctx.quit_requested = True
    p = ctx.player
    score = 5 if ending == "drowned" else p.score
    if ending == "drowned":
        p.score = min(p.score, 5)
    return [TEXTS[ending], f"*** The end: {ending.replace('_', ' ').title()} ***",
            f"You scored {score} of {p.max_score} points, rank {rank_for(ctx)}."]


class EndingGame(lib_npcs.NpcLibraryGame):
    """Library game that runs the tide and checks for endings after each command."""

    def submit(self, line: str) -> str:
        if bell_command(line) and not self.finished:
            reply = _ring(self.ctx)
            self.ctx.player.moves += 1
            self.emit(reply)
        else:
            reply = super().submit(line)
        extra = check_ending(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> EndingGame:
    """The Sunken Library with puzzles, Ysolde, the tide and all three endings."""
    game = lib_npcs.build_game()
    game.__class__ = EndingGame
    install(game)
    return game
