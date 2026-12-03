"""A* search on an ASCII grid with Manhattan heuristic."""
import heapq

GRID = """\
S..#......
.#.#.####.
.#...#....
.#####.##.
......#..G
"""


def solve(rows):
    cells = {(r, c): ch for r, row in enumerate(rows) for c, ch in enumerate(row)}
    start = next(p for p, ch in cells.items() if ch == "S")
    goal = next(p for p, ch in cells.items() if ch == "G")
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
    heap = [(h(start), 0, start)]
    best = {start: 0}
    prev = {}
    while heap:
        _, g, cur = heapq.heappop(heap)
        if cur == goal:
            path = [cur]
            while cur in prev:
                cur = prev[cur]
                path.append(cur)
            return path[::-1]
        if g > best[cur]:
            continue
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cur[0] + dr, cur[1] + dc)
            if cells.get(n, "#") != "#" and g + 1 < best.get(n, 1 << 30):
                best[n] = g + 1
                prev[n] = cur
                heapq.heappush(heap, (g + 1 + h(n), g + 1, n))
    return None


if __name__ == "__main__":
    rows = GRID.splitlines()
    path = solve(rows)
    if path is None:
        print("no path")
    else:
        out = [list(r) for r in rows]
        for r, c in path[1:-1]:
            out[r][c] = "*"
        print("\n".join("".join(r) for r in out))
        print("steps:", len(path) - 1)
