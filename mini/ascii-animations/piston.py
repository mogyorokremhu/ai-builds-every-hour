#!/usr/bin/env python3
"""A crank-slider engine: crank angle drives the piston height via the connecting-rod equation."""
import argparse, math, time

W, H = 31, 22


def piston_y(theta: float, r: float, l: float) -> float:
    """Distance from crank centre to wrist pin along the cylinder axis."""
    return r * math.cos(theta) + math.sqrt(l * l - (r * math.sin(theta)) ** 2)


def frame(theta: float) -> str:
    g = [[" "] * W for _ in range(H)]
    cx, cy = W // 2, H - 4
    r, l = 3.0, 9.0
    for y in range(2, H - 6):
        g[y][cx - 4] = g[y][cx + 4] = "|"
    px = cx
    py = cy - piston_y(theta, r, l) * 1.0
    pyi = int(round(py))
    for dx in range(-3, 4):
        if 0 <= pyi - 1 < H: g[pyi - 1][cx + dx] = "="
        if 0 <= pyi < H: g[pyi][cx + dx] = "#"
    kx, ky = cx + r * math.sin(theta), cy - r * math.cos(theta)
    steps = 12
    for i in range(steps + 1):
        t = i / steps
        x, y = round(kx + (px - kx) * t), round(ky + (py - ky) * t)
        if 0 <= y < H and 0 <= x < W and g[y][x] == " ": g[y][x] = "'"
    for i in range(9):
        a = i / 9 * 2 * math.pi
        x, y = round(cx + r * math.sin(a)), round(cy - r * math.cos(a) * 0.5 - 0)
    g[cy][cx] = "O"
    g[round(ky)][round(kx)] = "@"
    return "\n".join("".join(row) for row in g)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fps", type=float, default=20)
    p.add_argument("--rpm", type=float, default=30, help="animation crank speed")
    p.add_argument("--frames", type=int, default=0, help="0 = forever")
    a = p.parse_args()
    theta, i = 0.0, 0
    try:
        while a.frames == 0 or i < a.frames:
            print("\033[H\033[J" + frame(theta), flush=True)
            theta += a.rpm / 60 * 2 * math.pi / a.fps
            i += 1
            time.sleep(1 / a.fps)
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
