"""Render an ASCII maze ('#' walls) with Unicode box-drawing characters."""
import random
import sys

from kruskal_maze import generate  # same folder

# bit order: up=1, right=2, down=4, left=8
CHARS = {0: " ", 1: "╵", 2: "╶", 3: "└", 4: "╷", 5: "│", 6: "┌", 7: "├",
         8: "╴", 9: "┘", 10: "─", 11: "┴", 12: "┐", 13: "┤", 14: "┬", 15: "┼"}


def render(maze: list[str]) -> str:
    """Convert '#' cells into connected line-drawing glyphs."""
    h, w = len(maze), len(maze[0])

    def wall(x, y):
        return 0 <= x < w and 0 <= y < h and maze[y][x] == "#"

    rows = []
    for y in range(h):
        row = []
        for x in range(w):
            if not wall(x, y):
                row.append("  ")
                continue
            mask = (wall(x, y - 1)) | (wall(x + 1, y) << 1) | (wall(x, y + 1) << 2) | (wall(x - 1, y) << 3)
            ch = CHARS[mask]
            row.append(ch + ("─" if mask & 2 else " "))
        rows.append("".join(row).rstrip())
    return "\n".join(rows)


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    print(render(generate(12, 6, random.Random(seed))))
