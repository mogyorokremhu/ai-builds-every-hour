"""Performance check on big worlds (task 19.4).

Generates large scaffold worlds and times parsing, building and playing a fixed command script,
so slowdowns show up as numbers instead of feelings.

CLI: python -m advent.bench [--rooms N ...] [--turns N] [--seed S] [--budget SECONDS]
     (exit code 1 when any measured phase exceeds the budget)
"""
from __future__ import annotations

import argparse
import sys
import time
from dataclasses import dataclass

from .advparser import load_text
from .game import Game
from .player import Player
from .scaffold import generate

WALK = ["look", "inventory", "take all", "east", "west", "north", "south", "examine chest", "wait",
        "go east", "go east", "look", "go west", "score", "drop all"]


@dataclass
class BenchRow:
    """Timings (seconds) for one world size."""

    rooms: int
    chars: int
    parse: float
    play: float
    commands: int

    @property
    def per_command_ms(self) -> float:
        return 1000 * self.play / max(1, self.commands)

    def worst(self) -> float:
        return max(self.parse, self.play)


def bench_size(rooms: int, turns: int = 300, seed: int = 0) -> BenchRow:
    """Time parsing a generated world of ``rooms`` rooms and issuing ``turns`` commands."""
    text = generate("Bench", rooms, seed)
    t0 = time.perf_counter()
    built = load_text(text)
    parse = time.perf_counter() - t0
    game = Game(built.world, Player(built.start), built.intro)
    game.start()
    t1 = time.perf_counter()
    n = 0
    while n < turns and not game.finished:
        game.submit(WALK[n % len(WALK)])
        n += 1
    return BenchRow(rooms, len(text), parse, time.perf_counter() - t1, n)


def run(sizes: list[int], turns: int = 300, seed: int = 0) -> list[BenchRow]:
    return [bench_size(r, turns, seed) for r in sizes]


def table(rows: list[BenchRow]) -> str:
    out = [f"{'rooms':>6} {'chars':>8} {'parse s':>9} {'play s':>8} {'ms/cmd':>8}"]
    for r in rows:
        out.append(f"{r.rooms:>6} {r.chars:>8} {r.parse:>9.3f} {r.play:>8.3f} {r.per_command_ms:>8.2f}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m advent.bench", description=__doc__.splitlines()[0])
    ap.add_argument("--rooms", type=int, nargs="+", default=[10, 100, 500, 1000])
    ap.add_argument("--turns", type=int, default=300)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--budget", type=float, default=10.0, help="max seconds per phase")
    a = ap.parse_args(argv)
    rows = run(a.rooms, a.turns, a.seed)
    print(table(rows))
    slow = [r for r in rows if r.worst() > a.budget]
    for r in slow:
        print(f"SLOW: {r.rooms} rooms took {r.worst():.2f}s (budget {a.budget}s)")
    return 1 if slow else 0


if __name__ == "__main__":
    sys.exit(main())
