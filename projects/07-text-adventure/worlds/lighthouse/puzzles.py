"""Puzzle wiring for The Lighthouse Keeper (task 15.3).

`build_game()` loads the world files, turns the plain items into real doors and containers,
and installs the puzzle chain from DESIGN.md: the driftwood key, the boathouse and hatch locks,
the dark oil store with a fuelled lantern, the logbook-coded drawer, the wick+oil recipe,
the three-peal bell, hidden exits, the midnight timer and the lamp itself.
"""
from __future__ import annotations

import importlib
from dataclasses import dataclass
from pathlib import Path

from advent import crafting, codelocks, scoring
from advent.advinclude import build_file, load_file
from advent.clock import turn_count
from advent.containers import Container
from advent.darkness import set_dark
from advent.doors import Door
from advent.game import Game
from advent.light import add_light_source, source_of
from advent.model import Direction
from advent.parser import Command
from advent.player import Player
from advent.scripthooks import ScriptHooks
from advent.secret_exits import add_hidden_exit
from advent.timed import solve_timer, start_timer
from advent.verbs import Context, registry

for _m in ("verbs_containers", "verbs_locks", "verbs_take", "verbs_go", "verbs_look", "verbs_meta", "verbs_save",
           "verbs_supporters", "verbs_undo", "wearables", "hints", "dialogue_trees", "gifts", "darkness"):
    importlib.import_module(f"advent.{_m}")

DIR = Path(__file__).resolve().parent
MAIN = DIR / "main.adv"
DRAWER_CODE = "1907"
MIDNIGHT_TURNS = 90
BELL_PEALS = 3

AWARDS = {
    "key": (5, "found the rusty key"),
    "hatch": (10, "forced the cellar hatch"),
    "wick": (10, "salvaged the lamp wick"),
    "oil": (5, "found lamp oil"),
    "drawer": (15, "cracked the drawer code"),
    "flare": (10, "woke the gulls and found the flare"),
    "lamp": (35, "relit the Gull Point lamp"),
}


def _flags(world) -> set:
    return world.__dict__.setdefault("flags_set", set())


@dataclass
class DrawerLock(codelocks.CodeLock):
    """A code lock that opens a container and raises a flag once solved."""

    box: Container | None = None
    world: object = None

    def __setattr__(self, name, value):
        object.__setattr__(self, name, value)
        if name == "solved" and value and self.box is not None:
            self.box.is_open = True
            _flags(self.world).add("drawer_open")


def _wire_items(world, spec, pending: dict[str, str]) -> None:
    """Replace plain items by Doors/Containers according to the `.adv` properties."""
    for sec in spec.items:
        p, old = sec.props, world.items[sec.id]
        if p.get("locked") or p.get("key"):
            world.items[sec.id] = Door(old.id, old.name, old.description, old.aliases, False, old.weight,
                                       is_open=False, locked=bool(p.get("locked")), key_id=p.get("key"))
        elif p.get("container"):
            world.items[sec.id] = Container(old.id, old.name, old.description, old.aliases, False, old.weight,
                                            is_open=bool(p.get("open")), openable=True)
    for iid, loc in pending.items():
        box = world.items.get(loc)
        if isinstance(box, Container):
            box.contents.append(iid)
            world.item_location[iid] = None


def _ring(ctx: Context, cmd: Command) -> str:
    if ctx.player.location != "bell_tower" or cmd.noun not in ("bell", "bronze bell", ""):
        return "There is nothing here to ring."
    n = ctx.world.__dict__.get("bell_peals", 0) + 1
    ctx.world.__dict__["bell_peals"] = n
    if n < BELL_PEALS:
        return f"BONG. The bell shudders. Far below, gulls stir ({n} of {BELL_PEALS})."
    if "bell_rung" in _flags(ctx.world):
        return "BONG. The gulls ignore you now."
    _flags(ctx.world).add("bell_rung")
    ctx.world.move_item("flare", "bell_tower")
    return ("BONG! The third peal sends every gull off the cliff in a screaming white cloud. "
            "Their roost behind the bell is exposed: a signal flare lies in the straw.")


def _install_verbs() -> None:
    if not registry.has("ring"):
        registry.register("ring", "peal")(_ring)
    old = registry._handlers["light"]
    if getattr(old, "_lighthouse", False):
        return

    def light(ctx: Context, cmd: Command) -> str:
        if ctx.player.location == "lantern_room" and cmd.noun in ("pedestal", "burner", "beacon", "lamp pedestal"):
            return light_lamp(ctx)
        return old(ctx, cmd)

    light._lighthouse = True  # type: ignore[attr-defined]
    registry._handlers["light"] = light


def light_lamp(ctx: Context) -> str:
    """The finale of the puzzle chain: needs primed wick, crank and a lit lantern."""
    w, p = ctx.world, ctx.player
    if "lamp_lit" in _flags(w):
        return "The great lamp is already blazing."
    if not p.carrying("primed_wick"):
        return "The pedestal is bare: you need a wick soaked in oil."
    if not p.carrying("crank"):
        return "The rotation gear has no crank. The lens would never turn."
    src = source_of(w, "hand_lantern")
    if not p.carrying("hand_lantern") or src is None or not src.lit:
        return "You have no flame to touch to the wick. Carry your hand lantern, lit."
    for iid in ("primed_wick", "crank"):
        p.inventory.remove(iid)
        w.item_location[iid] = None
    solve_timer(w, "midnight", flag="lamp_lit")
    return ("You seat the oiled wick, fit the crank to the gear and touch the lantern flame to the brass. "
            "Light floods the prisms, and the great lens begins to turn. Out on the reef, a ship's horn answers.")


def check_awards(ctx: Context) -> list[str]:
    """Pay out awards for what the player now has or has done; returns announcements."""
    w, p, out = ctx.world, ctx.player, []
    door = w.items.get("cellar_hatch")
    states = {
        "key": p.carrying("rusty_key"),
        "hatch": isinstance(door, Door) and not door.locked,
        "wick": p.carrying("wick") or p.carrying("primed_wick"),
        "oil": p.carrying("oil_can") or p.carrying("primed_wick"),
        "drawer": "drawer_open" in _flags(w),
        "flare": p.carrying("flare") or "bell_rung" in _flags(w),
        "lamp": "lamp_lit" in _flags(w),
    }
    for aid, done in states.items():
        if done:
            msg = scoring.award(ctx, aid)
            if msg:
                out.append(msg)
    return out


class LighthouseGame(Game):
    """Game that pays puzzle awards after each command."""

    def submit(self, line: str) -> str:
        reply = super().submit(line)
        extra = check_awards(self.ctx)
        import endings
        import npcs
        extra = extra + npcs.pip_tick(self.ctx) + endings.check_rescue_award(self.ctx)
        extra = extra + endings.check_ending(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> LighthouseGame:
    """A fully wired, ready-to-play Lighthouse Keeper game."""
    built = build_file(MAIN)
    spec = load_file(MAIN)
    world = built.world
    _wire_items(world, spec, built.pending_locations)
    game = LighthouseGame(world, Player(built.start), built.intro)
    ctx = game.ctx
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(ctx, aid, pts, text)
    add_light_source(world, "hand_lantern", fuel=40)
    set_dark(world, "oil_store")
    world.move_item("flare", None)  # appears when the bell is rung
    world.move_item("primed_wick", None)
    crafting.add_recipe(ctx, crafting.Recipe(
        "prime_wick", ["wick", "oil_can"], "primed_wick", station="lantern_room",
        verb_text="You work lamp oil into the braided wick until it is dark and heavy."))
    drawer = world.items["drawer"]
    codelocks.add_lock(ctx, DrawerLock("drawer", "drawer dial", "keeper_study", DRAWER_CODE,
                                       box=drawer, world=world))
    add_hidden_exit(world.room("shingle"), Direction.DOWN, "sea_cave", "A gap behind the kelp.")
    add_hidden_exit(world.room("lantern_room"), Direction.UP, "roof_gallery", "A hatch to the gallery.")
    start_timer(world, "midnight", MIDNIGHT_TURNS,
                "Midnight. Out on the reef, a freighter's horn gives one long, despairing note.",
                fail_flag="midnight_passed",
                warnings={30: "The tower clock below chimes: thirty minutes to midnight.",
                          10: "Ten minutes to midnight. You can hear the ship's engines.",
                          3: "Three minutes! The freighter's lights are dreadfully close."})
    _install_verbs()
    import endings
    import npcs
    npcs.install(game)
    endings.install(game)
    ctx.script = ScriptHooks(ctx, (DIR / "puzzles.advs").read_text(encoding="utf-8"))
    return game


def deadline_left(game: Game) -> int:
    """Turns until midnight (0 once it has passed)."""
    from advent.timed import time_left
    return time_left(game.ctx.world, "midnight") or 0
