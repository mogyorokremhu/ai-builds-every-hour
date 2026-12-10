"""Missionaries and cannibals for any party size and boat capacity, solved with BFS.

Cannibals may never outnumber missionaries on a bank that has at least one missionary
(or in the boat-free state after a move). Prints the shortest sequence of trips, or says
that no solution exists (e.g. 4 pairs with a 2-seat boat).

Run: python missionaries_cannibals.py [pairs=3] [boat=2]
"""
from __future__ import annotations

import sys
from collections import deque


def ok(m: int, c: int, total: int) -> bool:
    if m and c > m:
        return False
    rm, rc = total - m, total - c
    return not (rm and rc > rm)


def solve(total: int = 3, boat: int = 2) -> list[tuple[int, int, str]] | None:
    """Return trips as (missionaries, cannibals, direction), or None if impossible."""
    start = (total, total, 0)  # missionaries and cannibals on the left, boat side (0=left)
    prev = {start: None}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        if cur[:2] == (0, 0):
            trips = []
            while prev[cur] is not None:
                cur, trip = prev[cur]
                trips.append(trip)
            return trips[::-1]
        m, c, side = cur
        have_m, have_c = (m, c) if side == 0 else (total - m, total - c)
        for dm in range(min(boat, have_m) + 1):
            for dc in range(min(boat - dm, have_c) + 1):
                if dm + dc == 0:
                    continue
                nm, nc = (m - dm, c - dc) if side == 0 else (m + dm, c + dc)
                nxt = (nm, nc, 1 - side)
                if nxt in prev or not ok(nm, nc, total):
                    continue
                prev[nxt] = (cur, (dm, dc, "→" if side == 0 else "←"))
                queue.append(nxt)
    return None


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    b = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    result = solve(n, b)
    if result is None:
        print(f"No solution for {n} pairs with a {b}-seat boat.")
    else:
        for i, (dm, dc, arrow) in enumerate(result, 1):
            print(f"{i:2}. {arrow} {dm}M {dc}C")
        print(f"{len(result)} trips")
