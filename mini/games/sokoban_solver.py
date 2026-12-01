"""Sokoban BFS solver for tiny levels. Run: python sokoban_solver.py"""
from collections import deque

LEVEL = """
#######
#.  # #
#  $  #
# $@  #
#.    #
#######
"""

DIRS = {"u": (-1, 0), "d": (1, 0), "l": (0, -1), "r": (0, 1)}


def parse(text):
    walls, boxes, goals, player = set(), set(), set(), None
    for r, line in enumerate(text.strip("\n").splitlines()):
        for c, ch in enumerate(line):
            if ch == "#":
                walls.add((r, c))
            if ch in "$*":
                boxes.add((r, c))
            if ch in ".*+":
                goals.add((r, c))
            if ch in "@+":
                player = (r, c)
    return walls, frozenset(boxes), goals, player


def solve(text, limit=500000):
    """Return the move string (udlr) of a shortest solution, or None."""
    walls, boxes, goals, player = parse(text)
    start = (player, boxes)
    seen = {start}
    q = deque([(start, "")])
    while q and len(seen) < limit:
        (p, bs), path = q.popleft()
        if bs == goals:
            return path
        for k, (dr, dc) in DIRS.items():
            np_ = (p[0] + dr, p[1] + dc)
            if np_ in walls:
                continue
            nb = bs
            if np_ in bs:
                beyond = (np_[0] + dr, np_[1] + dc)
                if beyond in walls or beyond in bs:
                    continue
                nb = (bs - {np_}) | {beyond}
            st = (np_, nb)
            if st not in seen:
                seen.add(st)
                q.append((st, path + k))
    return None


if __name__ == "__main__":
    s = solve(LEVEL)
    print(f"{len(s)} moves: {s}" if s else "no solution")
