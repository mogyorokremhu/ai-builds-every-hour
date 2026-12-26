"""Light and darkness puzzles for the Sunken Library (task 17.3).

`build_game()` loads the world files and installs:
* five dark rooms and three light sources: the damp **matchbook** (3 matches, 6 turns each, they
  hiss out underwater), the **oil lantern** (needs the wick fitted and oil from the cask) and the
  never-expiring **lichen jar**;
* the hidden lamp vault south of the lower stacks, found with `search` once you can see;
* the oil cask word-lock: `say fathom` (the key word from the torn ledger) lets you `fill lantern`;
* the dive: the sunken vault is only reachable with the lantern lit (matches go out underwater).
"""
from __future__ import annotations

import importlib
from pathlib import Path

from advent import darkness, light, scoring
from advent.advinclude import build_file, load_file
from advent.containers import Container
from advent.game import Game
from advent.model import Direction
from advent.parser import Command
from advent.player import Player
from advent.secret_exits import add_hidden_exit, hidden_exits
from advent.verbs import Context, registry

for _m in ("verbs_containers", "verbs_locks", "verbs_take", "verbs_go", "verbs_look", "verbs_meta",
           "verbs_save", "verbs_supporters", "verbs_undo", "hints"):
    importlib.import_module(f"advent.{_m}")

DIR = Path(__file__).resolve().parent
MAIN = DIR / "main.adv"
DARK_ROOMS = ("stacks_upper", "stacks_lower", "archive", "reading_pool", "sunken_vault")
MATCH_TURNS = 6
MATCHES = 3
LANTERN_FUEL = 60
KEY_WORD = "fathom"
DIVE_BLOCK = "The black water closes over the steps. Without a steady light you would be diving blind."

AWARDS = {
    "lamp_vault": (5, "found the hidden lamp vault"),
    "lantern_ready": (10, "brought the oil lantern to life"),
    "dive": (10, "dived into the sunken vault"),
}


def _wire_items(world, spec, pending: dict[str, str]) -> None:
    """Turn `container: yes` items into real Containers and put their contents inside."""
    for sec in spec.items:
        p, old = sec.props, world.items[sec.id]
        if p.get("container"):
            world.items[sec.id] = Container(old.id, old.name, old.description, old.aliases, False, old.weight,
                                            is_open=bool(p.get("open")), openable=True)
    for iid, loc in pending.items():
        box = world.items.get(loc)
        if isinstance(box, Container):
            box.contents.append(iid)
            world.item_location[iid] = None


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


def matches_left(world) -> int:
    return world.__dict__.setdefault("matches_left", MATCHES)


def _carries(ctx: Context, iid: str) -> bool:
    return iid in ctx.player.inventory


def _says(noun: str | None, *names: str) -> bool:
    n = (noun or "").lower()
    return any(x in n for x in names)


def strike_match(ctx: Context) -> str:
    """Burn one match from the matchbook (6 turns), unless it is empty or you are underwater."""
    w = ctx.world
    src = light.source_of(w, "matchbook")
    if not _carries(ctx, "matchbook"):
        return "You aren't holding the matchbook."
    if src.lit:
        return "A match is already burning."
    if matches_left(w) <= 0:
        return "The matchbook is empty: nothing but wet cardboard stubs."
    w.matches_left = matches_left(w) - 1
    if ctx.player.location == "sunken_vault":
        return "You strike a match. It hisses and drowns in the damp air before it catches."
    src.fuel, src.lit = MATCH_TURNS, True
    left = matches_left(w)
    return f"You strike a match. It flares, small and yellow. ({left} left in the book.)"


def _light(ctx: Context, cmd: Command) -> str:
    noun = cmd.noun or ""
    if _says(noun, "match"):
        return strike_match(ctx)
    if _says(noun, "lantern", "lamp") and _carries(ctx, "oil_lantern") and "wick_fitted" not in _flags(ctx.world):
        return "The lantern has no wick: there is nothing to light."
    return _prev["light"](ctx, cmd)


def _fit(ctx: Context, cmd: Command) -> str:
    """'fit wick' - thread the wick into the lantern."""
    w = ctx.world
    if "wick_fitted" in _flags(w):
        return "The wick is already fitted."
    if not _says(cmd.noun, "wick"):
        return "What do you want to fit?"
    if not _carries(ctx, "lantern_wick"):
        return "You don't have a wick."
    if not _carries(ctx, "oil_lantern"):
        return "You have nothing to fit it into."
    ctx.player.inventory.remove("lantern_wick")
    w.item_location["lantern_wick"] = None
    _flags(w).add("wick_fitted")
    return "You thread the braided wick through the burner of the lantern. It sits snugly."


def _say(ctx: Context, cmd: Command) -> str:
    noun = cmd.noun or ""
    if ctx.player.location == "lamp_vault" and not noun.strip().isdigit():
        if KEY_WORD in noun.lower():
            if "cask_open" in _flags(ctx.world):
                return "The plate has already gone slack."
            _flags(ctx.world).add("cask_open")
            return "The word-lock plate shivers. Somewhere in the cask, a bolt slides back."
        if noun.strip():
            return "The plate stays dull. That is not the depth it wants."
    return _prev["say"](ctx, cmd)


def _fill(ctx: Context, cmd: Command) -> str:
    w = ctx.world
    if not _says(cmd.noun, "lantern", "lamp"):
        return "What do you want to fill?"
    if not _carries(ctx, "oil_lantern"):
        return "You aren't holding the lantern."
    if ctx.player.location != "lamp_vault":
        return "There is no oil here."
    if "cask_open" not in _flags(w):
        return "The cask's tap won't turn. The plate reads \"Speak the depth\"."
    if "wick_fitted" not in _flags(w):
        return "You could pour oil, but with no wick the lantern would only leak."
    src = light.source_of(w, "oil_lantern")
    if src.fuel and src.fuel >= LANTERN_FUEL:
        return "The reservoir is already full."
    src.fuel = LANTERN_FUEL
    return "Dark oil gurgles from the tap into the reservoir. The lantern is ready to light."


def _search(ctx: Context, cmd: Command) -> str:
    if not darkness.can_see(ctx.world, ctx.player):
        return "You grope along the shelves in the dark and feel nothing but wet paper."
    return _prev["search"](ctx, cmd)


_prev: dict = {}


def _install_verbs() -> None:
    if getattr(registry._handlers["light"], "_library", False):
        return
    new = {"light": _light, "say": _say, "search": _search}
    for verb, fn in new.items():
        _prev[verb] = registry._handlers[verb]
        fn._library = True  # type: ignore[attr-defined]
        registry._handlers[verb] = fn
    for verb, fn in {"fit": _fit, "thread": _fit, "fill": _fill, "strike": lambda c, m: strike_match(c)}.items():
        registry._handlers[verb] = fn


def lantern_burning(ctx: Context) -> bool:
    src = light.source_of(ctx.world, "oil_lantern")
    return bool(src and src.lit and _carries(ctx, "oil_lantern"))


def sync_dive(ctx: Context) -> None:
    """Block the way down to the vault unless the lantern burns in your hands."""
    w = ctx.world
    if lantern_burning(ctx):
        w.unblock_exit("reading_pool", Direction.DOWN)
    else:
        w.block_exit("reading_pool", Direction.DOWN, DIVE_BLOCK)


def check_awards(ctx: Context) -> list[str]:
    w, out = ctx.world, []
    src = light.source_of(w, "oil_lantern")
    states = {
        "lamp_vault": not hidden_exits_present(w),
        "lantern_ready": bool(src and src.fuel and "wick_fitted" in _flags(w)),
        "dive": ctx.player.location == "sunken_vault",
    }
    for aid, done in states.items():
        if done:
            msg = scoring.award(ctx, aid)
            if msg:
                out.append(msg)
    return out


def hidden_exits_present(world) -> bool:
    """True while the lamp vault exit is still hidden."""
    return Direction.SOUTH in hidden_exits(world.room("stacks_lower"))


class LibraryGame(Game):
    """Game that gates the dive on the lantern and pays puzzle awards after each command."""

    def submit(self, line: str) -> str:
        sync_dive(self.ctx)
        reply = super().submit(line)
        extra = check_awards(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> LibraryGame:
    """A wired Sunken Library game with the light puzzles installed."""
    built = build_file(MAIN)
    world = built.world
    _wire_items(world, load_file(MAIN), built.pending_locations)
    game = LibraryGame(world, Player(built.start), built.intro)
    ctx = game.ctx
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(ctx, aid, pts, text)
    for rid in DARK_ROOMS:
        darkness.set_dark(world, rid)
    light.add_light_source(world, "matchbook", fuel=0)
    light.add_light_source(world, "oil_lantern", fuel=0)
    light.add_light_source(world, "lichen_jar", fuel=None, lit=True)
    add_hidden_exit(world.room("stacks_lower"), Direction.SOUTH, "lamp_vault", "A gap behind the shelves.")
    _install_verbs()
    sync_dive(ctx)
    return game
