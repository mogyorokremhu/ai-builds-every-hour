"""Ducci sequences: replace (a,b,c,d) by (|a-b|,|b-c|,|c-d|,|d-a|) until it repeats."""
from __future__ import annotations
import sys


def ducci(t: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(abs(t[i] - t[(i + 1) % len(t)]) for i in range(len(t)))


def trace(t: tuple[int, ...]) -> tuple[list[tuple[int, ...]], int]:
    """Return the steps and the index where the loop begins."""
    seen: dict[tuple[int, ...], int] = {}
    steps: list[tuple[int, ...]] = []
    while t not in seen:
        seen[t] = len(steps)
        steps.append(t)
        t = ducci(t)
    return steps, seen[t]


if __name__ == "__main__":
    start = tuple(int(x) for x in sys.argv[1:]) or (3, 17, 8, 42)
    steps, loop = trace(start)
    for i, s in enumerate(steps):
        print(i, s)
    print(f"loop starts at step {loop}, length {len(steps) - loop}")
