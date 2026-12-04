"""Apollonian-style circle packing in the terminal: greedy non-overlapping circles."""
import math
import random

W, H = 70, 32
ASPECT = 0.5


def main(seed: int = 3, tries: int = 4000) -> None:
    rnd = random.Random(seed)
    circles = []
    hh = H / ASPECT
    for _ in range(tries):
        x, y = rnd.uniform(0, W), rnd.uniform(0, hh)
        r = min(x, W - x, y, hh - y)
        for cx, cy, cr in circles:
            r = min(r, math.hypot(x - cx, y - cy) - cr)
        if r > 1.2:
            circles.append((x, y, r))
    grid = [[" "] * W for _ in range(H)]
    for cx, cy, cr in circles:
        for k in range(int(cr * 12) + 8):
            a = k / (int(cr * 12) + 8) * math.tau
            gx, gy = int(cx + cr * math.cos(a)), int((cy + cr * math.sin(a)) * ASPECT)
            if 0 <= gx < W and 0 <= gy < H:
                grid[gy][gx] = "o" if cr > 4 else "."
    print("\n".join("".join(r) for r in grid))
    print(f"{len(circles)} circles")


if __name__ == "__main__":
    main()
