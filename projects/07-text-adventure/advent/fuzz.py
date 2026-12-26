"""Random-command fuzzer (task 19.3).

Feeds seeded random commands to a fresh game and reports any Python exception (the engine must
answer every input with text, never crash). Commands are built from a verb list, words taken from
the world's own source text, directions and a few deliberately nasty strings.

CLI: python -m advent.fuzz FILE.adv [--runs N] [--turns N] [--seed S] [--verbose]
     (exit code 1 when any crash is found; a crash prints the seed and the command history)
"""
from __future__ import annotations

import argparse
import random
import re
import sys
import traceback
from dataclasses import dataclass, field
from pathlib import Path

from .advinclude import build_file
from .game import Game
from .player import Player

VERBS = ["look", "examine", "take", "drop", "open", "close", "unlock", "lock", "put", "give", "go",
         "push", "pull", "read", "eat", "drink", "wear", "light", "inventory", "wait", "search",
         "talk", "ask", "tell", "attack", "turn", "use", "save", "undo", "score", "hint", "again"]
DIRECTIONS = ["north", "south", "east", "west", "up", "down", "n", "s", "e", "w", "u", "d", "in", "out"]
PREPS = ["in", "on", "with", "to", "from", "at", "about", "under"]
NASTY = ["", "   ", "the", "all", "take all", "drop all except", "it", "them", "him", ",", ".", "'", '"',
         "x" * 300, "take take take", "go go", "put in on", "ask about about", "\t", "ünïcödé wörds",
         "take it it it", "open then close", "1 2 3", "!!!", "look; look", "wait wait wait wait"]


@dataclass
class Crash:
    """A command that made the engine raise, with the history that led to it."""

    seed: int
    history: list[str]
    error: str
    trace: str = ""

    def report(self) -> str:
        lines = [f"CRASH seed={self.seed} after {len(self.history)} command(s): {self.error}"]
        lines += [f"  > {c!r}" for c in self.history[-8:]]
        return "\n".join(lines)


@dataclass
class FuzzResult:
    """Totals over all fuzz runs."""

    runs: int = 0
    commands: int = 0
    finished_games: int = 0
    crashes: list[Crash] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.crashes

    def report(self) -> str:
        head = (f"{'OK' if self.ok else 'FAILED'}: {self.runs} run(s), {self.commands} command(s), "
                f"{self.finished_games} game(s) ended, {len(self.crashes)} crash(es)")
        return "\n".join([head] + [c.report() for c in self.crashes])


def vocabulary(source: str) -> list[str]:
    """Distinct lowercase words (3+ letters) found in the world source, used as noun candidates."""
    return sorted(set(re.findall(r"[a-z]{3,}", source.lower())))


def random_command(rng: random.Random, words: list[str]) -> str:
    """Build one random input line."""
    roll = rng.random()
    if roll < 0.08:
        return rng.choice(NASTY)
    if roll < 0.28:
        return rng.choice(DIRECTIONS) if rng.random() < 0.5 else "go " + rng.choice(DIRECTIONS)
    parts = [rng.choice(VERBS)]
    if words and rng.random() < 0.85:
        parts.append(rng.choice(words))
        if rng.random() < 0.3:
            parts += [rng.choice(PREPS), rng.choice(words)]
    return " ".join(parts)


def world_text(path: str | Path) -> str:
    """All text of a world file plus every .adv file in its folder (vocabulary source)."""
    p = Path(path)
    return "\n".join(f.read_text(encoding="utf-8") for f in sorted({p, *p.parent.glob("*.adv")}))


def fuzz_once(path: str | Path, seed: int, turns: int = 200) -> tuple[Crash | None, int, bool]:
    """Run one seeded session. Returns (crash or None, commands issued, game ended)."""
    rng = random.Random(seed)
    words = vocabulary(world_text(path))
    built = build_file(path)
    game = Game(built.world, Player(built.start), built.intro)
    game.start()
    history: list[str] = []
    for _ in range(turns):
        if game.finished:
            return None, len(history), True
        cmd = random_command(rng, words)
        history.append(cmd)
        try:
            reply = game.submit(cmd)
            if not isinstance(reply, str):
                raise TypeError(f"reply is {type(reply).__name__}, not str")
        except Exception as exc:  # noqa: BLE001 - the whole point is to catch everything
            return Crash(seed, history, f"{type(exc).__name__}: {exc}", traceback.format_exc()), len(history), False
    return None, len(history), game.finished


def fuzz(path: str | Path, runs: int = 20, turns: int = 200, seed: int = 0) -> FuzzResult:
    """Run `runs` sessions with seeds seed, seed+1, ..."""
    res = FuzzResult()
    for i in range(runs):
        crash, n, ended = fuzz_once(path, seed + i, turns)
        res.runs += 1
        res.commands += n
        res.finished_games += ended
        if crash:
            res.crashes.append(crash)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="advent.fuzz", description=__doc__.split("\n")[0])
    ap.add_argument("world")
    ap.add_argument("--runs", type=int, default=20)
    ap.add_argument("--turns", type=int, default=200)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--verbose", action="store_true", help="print stack traces of crashes")
    args = ap.parse_args(argv)
    res = fuzz(args.world, args.runs, args.turns, args.seed)
    print(res.report())
    if args.verbose:
        for c in res.crashes:
            print(c.trace, file=sys.stderr)
    return 0 if res.ok else 1


if __name__ == "__main__":
    sys.exit(main())
