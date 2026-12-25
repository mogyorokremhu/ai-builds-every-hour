"""Brainfuck run-length analyser: how well does a program compress when repeated commands are folded?

Prints each run like `+x5` and the overall ratio. Usage: python bf_run_length.py [program]
"""
from __future__ import annotations

import sys
from itertools import groupby

DEMO = "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++."


def clean(src: str) -> str:
    """Keep only the eight Brainfuck commands."""
    return "".join(c for c in src if c in "+-<>[].,")


def runs(src: str) -> list[tuple[str, int]]:
    """Run-length encode the program: [('+', 8), ('[', 1), ...]."""
    return [(k, len(list(g))) for k, g in groupby(clean(src))]


def encode(src: str) -> str:
    """Human-readable folded form, e.g. '+x8 [ >'."""
    return " ".join(k if n == 1 else f"{k}x{n}" for k, n in runs(src))


def main() -> None:
    src = clean(sys.argv[1] if len(sys.argv) > 1 else DEMO)
    folded = runs(src)
    print(encode(src))
    print(f"{len(src)} commands -> {len(folded)} runs ({100 * len(folded) / max(1, len(src)):.0f}% of original)")


if __name__ == "__main__":
    main()
