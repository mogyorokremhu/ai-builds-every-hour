"""Play a world in the terminal with formatting options (task 19.5).

CLI: python -m advent.play FILE.adv [--colour auto|always|never] [--width N]
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from .colour import MODES, Style, colour_enabled
from .game import Game


def load_game(path: str) -> Game:
    """Build a Game from a .adv file."""
    from .advparser import load_text
    from .player import Player

    built = load_text(Path(path).read_text(encoding="utf-8"))
    return Game(built.world, Player(built.start), built.intro)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="advent.play", description="Play an .adv world.")
    ap.add_argument("file")
    ap.add_argument("--colour", "--color", choices=MODES, default="auto")
    ap.add_argument("--width", type=int, default=-1, help="wrap width (0 = off, default = terminal)")
    args = ap.parse_args(argv)
    width = args.width if args.width >= 0 else min(shutil.get_terminal_size((80, 24)).columns, 100)
    style = Style(width=width, colour=colour_enabled(args.colour, sys.stdout))
    game = load_game(args.file)
    game.play(write=lambda t: print(style.render(t)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
