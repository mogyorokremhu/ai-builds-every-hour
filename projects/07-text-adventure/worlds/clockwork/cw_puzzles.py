"""Puzzle wiring for Clockwork Manor (task 16.3): bookcase date-order lock and the gear-lever chain.

`build_game()` loads the world files and installs:
* the library bookcase: pull the volumes in date order (1893, 1907, 1921; clue in the gallery
  portraits) and it slides aside, revealing the workshop to the north;
* the three linked gear-cellar levers: only one pattern engages the drive train, which unlocks
  the hatch from the belfry up to the clock face (a `SwitchGate`).
"""
from __future__ import annotations

import importlib
from pathlib import Path

from advent import scoring, switches
from advent.advinclude import build_file, load_file
from advent.containers import Container
from advent.doors import Door, attach_door
from advent.game import Game
from advent.model import Direction
from advent.parser import Command
from advent.player import Player
from advent.secret_exits import add_hidden_exit, reveal_exit
from advent.verbs import Context, registry

for _m in ("verbs_containers", "verbs_locks", "verbs_take", "verbs_go", "verbs_look", "verbs_meta",
           "verbs_save", "verbs_supporters", "verbs_undo", "hints"):
    importlib.import_module(f"advent.{_m}")

DIR = Path(__file__).resolve().parent
MAIN = DIR / "main.adv"
BOOK_ORDER = ("vol_1893", "vol_1907", "vol_1921")
GEAR_PATTERN = {"lever_a": 1, "lever_b": 0, "lever_c": 1}

AWARDS = {
    "bookcase": (10, "slid the bookcase aside"),
    "drive_train": (15, "engaged the drive train"),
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


def _pulled(world) -> list[str]:
    return world.__dict__.setdefault("book_pulls", [])


def _book_id(ctx: Context, phrase: str) -> str | None:
    words = phrase.lower().split()
    for iid in BOOK_ORDER:
        item = ctx.world.items[iid]
        names = set(item.name.lower().split()) | {a.lower() for a in item.aliases}
        if words and (phrase.lower() in names or all(w in names for w in words)):
            return iid
    return None


def pull_book(ctx: Context, iid: str) -> str:
    """Record a volume pull; the right order opens the bookcase, a wrong one resets it."""
    w = ctx.world
    if "bookcase_open" in _flags(w):
        return "The bookcase has already slid aside."
    pulls = _pulled(w)
    name = w.items[iid].name
    if iid in pulls:
        return f"The {name} is already pulled out as far as it goes."
    pulls.append(iid)
    if pulls != list(BOOK_ORDER[: len(pulls)]):
        pulls.clear()
        return f"You pull the {name}. Somewhere in the wall, a ratchet clacks and every volume springs back."
    if len(pulls) < len(BOOK_ORDER):
        return f"You pull the {name} and feel a catch engage behind the shelf."
    _flags(w).add("bookcase_open")
    reveal_exit(w.room("library"), Direction.NORTH)
    return ("You pull the last volume. With a groan of counterweights the whole bookcase slides aside, "
            "revealing a passage north to the clockmaker's workshop.")


def _pull(ctx: Context, cmd: Command) -> str:
    """'pull red book' works on library volumes; levers keep using the switch verb."""
    if ctx.player.location == "library" and cmd.noun:
        iid = _book_id(ctx, cmd.noun.replace("book", "").strip() or cmd.noun)
        if iid is None:
            iid = _book_id(ctx, cmd.noun)
        if iid is not None:
            return pull_book(ctx, iid)
    return _lever_pull(ctx, cmd)


_lever_pull = registry._handlers["pull"]


def _install_verbs() -> None:
    if getattr(registry._handlers["pull"], "_clockwork", False):
        return
    _pull._clockwork = True  # type: ignore[attr-defined]
    registry._handlers["pull"] = _pull


def check_awards(ctx: Context) -> list[str]:
    w, out = ctx.world, []
    states = {"bookcase": "bookcase_open" in _flags(w)}
    for aid, done in states.items():
        if done:
            msg = scoring.award(ctx, aid)
            if msg:
                out.append(msg)
    return out


class ClockworkGame(Game):
    """Game that pays puzzle awards after each command."""

    def submit(self, line: str) -> str:
        reply = super().submit(line)
        extra = check_awards(self.ctx)
        if extra:
            text = "\n".join(extra)
            self.emit(text)
            reply += "\n" + text
        return reply


def build_game() -> ClockworkGame:
    """A wired Clockwork Manor game with the bookcase and gear-lever puzzles installed."""
    built = build_file(MAIN)
    world = built.world
    _wire_items(world, load_file(MAIN), built.pending_locations)
    game = ClockworkGame(world, Player(built.start), built.intro)
    ctx = game.ctx
    for aid, (pts, text) in AWARDS.items():
        scoring.declare(ctx, aid, pts, text)
    add_hidden_exit(world.room("library"), Direction.NORTH, "workshop", "The bookcase has slid aside.")
    # Belfry hatch up to the clock face, locked until the drive train is engaged.
    world.room("belfry").add_exit(Direction.UP, "clock_face")
    world.room("clock_face").add_exit(Direction.DOWN, "belfry")
    hatch = Door("drive_hatch", "iron hatch", "A heavy iron hatch in the belfry ceiling, wired to the drive train.",
                 ["hatch"], False, 0, is_open=False, locked=True)
    attach_door(world, "belfry", Direction.UP, hatch)
    switches.add_lever(ctx, switches.Lever("lever_a", "left lever", "gear_cellar", 2, 0, {"lever_b": 1}))
    switches.add_lever(ctx, switches.Lever("lever_b", "middle lever", "gear_cellar", 2, 0, {"lever_c": 1}))
    switches.add_lever(ctx, switches.Lever("lever_c", "right lever", "gear_cellar", 2, 0))
    switches.add_gate(ctx, switches.SwitchGate("drive_train", "belfry", "hatch", dict(GEAR_PATTERN)))
    _install_verbs()
    return game
