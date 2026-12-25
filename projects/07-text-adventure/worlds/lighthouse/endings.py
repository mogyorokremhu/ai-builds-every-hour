"""Endings for The Lighthouse Keeper (task 15.5): Beacon, Lone Light and Wreck.

* `rescue maren` (also `assist`/`lift`) at the bell tower, once the lamp burns and Maren has been
  warmed with the oilskin, carries her down: +10 points (the last ten of the 100).
* Reaching the jetty with the lamp lit ends the game: *Beacon* if Maren was rescued, *Lone Light* if
  you never found her. Once you have seen her in the bell tower the jetty only reminds you to fetch her.
* If midnight passes with the lamp dark the game ends at once with *Wreck*.
`check_ending(ctx)` is called after every command; `ending_of(world)` reports which ending fired.
"""
from __future__ import annotations

from advent import actors, scoring
from advent.parser import Command
from advent.scoring import rank_for
from advent.verbs import Context, registry

RESCUE_POINTS = 10

TEXTS = {
    "beacon": ("BEACON. You help Maren down the spiral stair, step by painful step, while the great lens sweeps "
               "the dark water. The Alder Grace slides past the reef with forty souls on deck, and a gull cries "
               "from the roof. By dawn there is a lifeboat at the jetty and a kettle on the stove."),
    "lone_light": ("LONE LIGHT. You reach the jetty as the beam wheels over the sea and the freighter's horn "
                   "fades safely away. Behind you, somewhere high in the tower, a bell tolls once, and you "
                   "realise you never brought the keeper down."),
    "wreck": ("WRECK. The horn sounds once more, closer, then a terrible grinding carries across the water. "
              "Without the light the Alder Grace has found the reef. You stand in the dark tower and "
              "listen. Some midnights cannot be undone."),
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def ending_of(world) -> str | None:
    """The id of the ending that has fired, or None while the game is still on."""
    return world.__dict__.get("ending")


def _rescue(ctx: Context, cmd: Command) -> str:
    w, p = ctx.world, ctx.player
    if cmd.noun not in ("maren", "keeper", "maren holt", ""):
        return "You can't rescue that."
    if actors.actor_location(w, "maren") != p.location:
        return "Maren is not here." if "maren_rescued" not in _flags(w) else "You are already carrying Maren."
    if "lamp_lit" not in _flags(w):
        return "Maren shakes her head. \"The lamp first. Forty lives are worth more than my leg.\""
    if "maren_warm" not in _flags(w):
        return "Maren is shivering too hard to be moved. She needs something warm and waterproof first."
    actors.move_actor(w, "maren", None)
    _flags(w).add("maren_rescued")
    return ("You loop her arm over your shoulders and lift. Maren grits her teeth, then laughs shakily as the two of "
            "you begin the long way down. Head for the jetty.")


def install(game) -> None:
    """Declare the rescue award and register the rescue verb (idempotent)."""
    scoring.declare(game.ctx, "rescue", RESCUE_POINTS, "carried Maren to safety")
    if not registry.has("rescue"):
        registry.register("rescue", "assist", "lift")(_rescue)


def check_rescue_award(ctx: Context) -> list[str]:
    """Pay the rescue award once Maren has been carried out."""
    if "maren_rescued" in _flags(ctx.world):
        msg = scoring.award(ctx, "rescue")
        return [msg] if msg else []
    return []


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
    if "midnight_passed" in f and "lamp_lit" not in f:
        return _finish(ctx, "wreck")
    if ctx.player.location == "bell_tower":
        f.add("maren_found")
    if "lamp_lit" in f and ctx.player.location == "jetty":
        if "maren_rescued" in f:
            return _finish(ctx, "beacon")
        if "maren_found" in f:
            # The way back to the tower crosses the jetty, so passing through must not end the game.
            return ["You pause on the jetty. Maren is still up in the bell tower; the cliff path east of the "
                    "shingle leads back to her."]
        return _finish(ctx, "lone_light")
    return []
