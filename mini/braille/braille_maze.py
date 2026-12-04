"""Generate a perfect maze (recursive backtracker) and render walls as braille pixels."""
import random
import sys

POS = [(0, 0, 0x01), (1, 0, 0x02), (2, 0, 0x04), (0, 1, 0x08), (1, 1, 0x10), (2, 1, 0x20), (3, 0, 0x40), (3, 1, 0x80)]


def maze(w: int, h: int, seed: int = 1) -> list:
    rnd = random.Random(seed)
    W, H = 2 * w + 1, 2 * h + 1
    g = [[True] * W for _ in range(H)]
    stack = [(0, 0)]
    g[1][1] = False
    seen = {(0, 0)}
    while stack:
        x, y = stack[-1]
        nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= x + dx < w and 0 <= y + dy < h and (x + dx, y + dy) not in seen]
        if not nb:
            stack.pop()
            continue
        nx, ny = rnd.choice(nb)
        g[y + ny + 1][x + nx + 1] = False
        g[2 * ny + 1][2 * nx + 1] = False
        seen.add((nx, ny))
        stack.append((nx, ny))
    return g


def render(g: list) -> str:
    H, W = len(g), len(g[0])
    out = []
    for cy in range(0, H, 4):
        line = []
        for cx in range(0, W, 2):
            bits = 0
            for r, c, b in POS:
                y, x = cy + r, cx + c
                if y < H and x < W and g[y][x]:
                    bits |= b
            line.append(chr(0x2800 + bits))
        out.append("".join(line))
    return "\n".join(out)


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(render(maze(20, 12, seed)))
