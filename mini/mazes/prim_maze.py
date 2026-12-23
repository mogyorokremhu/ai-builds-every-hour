"""Perfect maze via randomized Prim's algorithm: python prim_maze.py [w h seed]."""
import random
import sys


def prim(w, h, rng):
    """Return a set of frozenset({cellA, cellB}) passages forming a spanning tree."""
    start = (0, 0)
    seen = {start}
    frontier = []

    def add(c):
        x, y = c
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if 0 <= n[0] < w and 0 <= n[1] < h and n not in seen:
                frontier.append((c, n))

    add(start)
    passages = set()
    while frontier:
        i = rng.randrange(len(frontier))
        frontier[i], frontier[-1] = frontier[-1], frontier[i]
        a, b = frontier.pop()
        if b in seen:
            continue
        seen.add(b)
        passages.add(frozenset((a, b)))
        add(b)
    return passages


def render(w, h, passages):
    rows = ["+" + "--+" * w]
    for y in range(h):
        line, under = "|", "+"
        for x in range(w):
            line += "  " + (" " if frozenset(((x, y), (x + 1, y))) in passages else "|")
            under += ("  " if frozenset(((x, y), (x, y + 1))) in passages else "--") + "+"
        rows += [line, under]
    return "\n".join(rows)


if __name__ == "__main__":
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    p = prim(w, h, random.Random(seed))
    print(render(w, h, p))
    print(f"passages={len(p)} (expect {w * h - 1})")
