"""Wolf, goat and cabbage river crossing, solved by BFS over (farmer, wolf, goat, cabbage) sides.

The farmer's boat carries him plus at most one item. Left alone together, the wolf eats the goat
and the goat eats the cabbage. BFS gives the shortest plan (7 crossings).

Run: python wolf_goat_cabbage.py
"""
from __future__ import annotations

from collections import deque

ITEMS = ("wolf", "goat", "cabbage")


def safe(state: tuple[int, ...]) -> bool:
    farmer, wolf, goat, cabbage = state
    if wolf == goat != farmer:
        return False
    if goat == cabbage != farmer:
        return False
    return True


def neighbours(state: tuple[int, ...]):
    farmer = state[0]
    for carry in (None, *range(3)):
        if carry is not None and state[1 + carry] != farmer:
            continue
        new = list(state)
        new[0] = 1 - farmer
        if carry is not None:
            new[1 + carry] = 1 - farmer
        if safe(tuple(new)):
            yield carry, tuple(new)


def solve() -> list[str]:
    start, goal = (0, 0, 0, 0), (1, 1, 1, 1)
    prev: dict[tuple[int, ...], tuple[tuple[int, ...], int | None]] = {}
    seen = {start}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        if cur == goal:
            break
        for carry, nxt in neighbours(cur):
            if nxt not in seen:
                seen.add(nxt)
                prev[nxt] = (cur, carry)
                queue.append(nxt)
    steps: list[str] = []
    cur = goal
    while cur != start:
        before, carry = prev[cur]
        side = "right" if cur[0] else "left"
        steps.append(f"Cross to the {side} bank" + (f" with the {ITEMS[carry]}" if carry is not None else " alone"))
        cur = before
    return steps[::-1]


if __name__ == "__main__":
    plan = solve()
    for i, s in enumerate(plan, 1):
        print(f"{i}. {s}")
    print(f"{len(plan)} crossings")
