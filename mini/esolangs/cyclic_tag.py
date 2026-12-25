"""Cyclic tag system: a minimal Turing-complete esolang.

Productions are a cyclic list of bit strings. Each step reads the leftmost data bit and advances to the
next production; if the bit was 1, the production is appended to the data. A step on empty data halts.
Usage: python cyclic_tag.py [productions e.g. 110,0,1] [data e.g. 1] [max_steps]
"""
from __future__ import annotations

import sys


def run(productions: list[str], data: str, max_steps: int = 40) -> list[tuple[int, str]]:
    """Return the (step, data) history until the data empties or max_steps is reached."""
    history = [(0, data)]
    for step in range(1, max_steps + 1):
        if not data:
            break
        head, data = data[0], data[1:]
        if head == "1":
            data += productions[(step - 1) % len(productions)]
        history.append((step, data))
    return history


def main() -> None:
    prods = (sys.argv[1] if len(sys.argv) > 1 else "110,0,1").split(",")
    data = sys.argv[2] if len(sys.argv) > 2 else "1"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    for step, d in run(prods, data, limit):
        print(f"{step:3d}: {d or '(empty)'}")


if __name__ == "__main__":
    main()
