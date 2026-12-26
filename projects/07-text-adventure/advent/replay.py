"""Transcript replay (task 19.2).

Replays the commands of a saved transcript on a fresh game and compares every reply with the
recorded one, so a transcript works as a golden regression test for a world.

CLI: python -m advent.replay FILE.adv TRANSCRIPT [--quiet]   (exit code 1 on any difference)
"""
from __future__ import annotations

import argparse
import difflib
import sys
from dataclasses import dataclass, field
from pathlib import Path

from .game import Game
from .transcript import Recorder, Transcript, load_transcript


@dataclass
class Mismatch:
    """One turn whose reply differs from the recording (index -1 = the opening text)."""

    index: int
    command: str
    expected: str
    actual: str

    def diff(self) -> str:
        lines = difflib.unified_diff(self.expected.split("\n"), self.actual.split("\n"),
                                     "expected", "actual", lineterm="")
        return "\n".join(lines)


@dataclass
class ReplayResult:
    """Outcome of a replay: how many turns ran and which of them differed."""

    turns: int = 0
    mismatches: list[Mismatch] = field(default_factory=list)
    missing: int = 0  # recorded turns not played because the game ended early

    @property
    def ok(self) -> bool:
        return not self.mismatches and not self.missing

    def report(self) -> str:
        if self.ok:
            return f"OK: {self.turns} turns match"
        out = [f"FAILED: {len(self.mismatches)} differing turn(s) of {self.turns}"]
        if self.missing:
            out.append(f"{self.missing} recorded turn(s) were not played (game ended early)")
        for m in self.mismatches:
            label = "opening" if m.index < 0 else f"turn {m.index + 1} '{m.command}'"
            out.append(f"--- {label}")
            out.append(m.diff())
        return "\n".join(out)


def _norm(text: str) -> str:
    """Ignore trailing spaces and surrounding blank lines when comparing replies."""
    return "\n".join(ln.rstrip() for ln in text.strip("\n").split("\n"))


def replay(game: Game, transcript: Transcript, check_opening: bool = True) -> ReplayResult:
    """Play `transcript.commands()` on `game` and compare each reply with the recording."""
    rec = Recorder(game)
    res = ReplayResult()
    opening = rec.start()
    if check_opening and transcript.opening and _norm(opening) != _norm(transcript.opening):
        res.mismatches.append(Mismatch(-1, "", transcript.opening, opening))
    for i, entry in enumerate(transcript.entries):
        if game.finished:
            res.missing = len(transcript.entries) - i
            break
        reply = rec.send(entry.command)
        res.turns += 1
        if _norm(reply) != _norm(entry.reply):
            res.mismatches.append(Mismatch(i, entry.command, entry.reply, reply))
    return res


def main(argv: list[str] | None = None) -> int:
    from .advparser import load_text
    from .player import Player
    ap = argparse.ArgumentParser(prog="advent.replay", description=__doc__.split("\n")[0])
    ap.add_argument("file", help=".adv world file")
    ap.add_argument("transcript", help="transcript saved by advent.transcript (text or JSON)")
    ap.add_argument("--quiet", action="store_true", help="print only the exit code result line")
    args = ap.parse_args(argv)
    built = load_text(Path(args.file).read_text(encoding="utf-8"))
    game = Game(built.world, Player(built.start), built.intro)
    res = replay(game, load_transcript(args.transcript))
    text = res.report()
    print(text.split("\n")[0] if args.quiet else text)
    return 0 if res.ok else 1


if __name__ == "__main__":
    sys.exit(main())
