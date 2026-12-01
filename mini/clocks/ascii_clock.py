"""Draw an analog clock face in ASCII for a given time (default: now, UTC)."""
import math
import sys
from datetime import datetime, timezone


def draw(h: int, m: int, s: int = 0, r: int = 10) -> str:
    w, hgt = r * 4 + 3, r * 2 + 3
    grid = [[" "] * w for _ in range(hgt)]
    cx, cy = w // 2, hgt // 2

    def put(x: float, y: float, ch: str) -> None:
        ix, iy = int(round(cx + x * 2)), int(round(cy + y))
        if 0 <= ix < w and 0 <= iy < hgt:
            grid[iy][ix] = ch

    for k in range(60):
        a = math.radians(k * 6)
        ch = "o" if k % 5 == 0 else "."
        put(math.sin(a) * r, -math.cos(a) * r, ch)

    def hand(angle_deg: float, length: float, ch: str) -> None:
        a = math.radians(angle_deg)
        n = int(length * 2)
        for i in range(1, n + 1):
            d = i / 2
            put(math.sin(a) * d, -math.cos(a) * d, ch)

    hand(s * 6, r * 0.9, "'")
    hand((m + s / 60) * 6, r * 0.85, "m")
    hand(((h % 12) + m / 60) * 30, r * 0.55, "H")
    grid[cy][cx] = "+"
    return "\n".join("".join(row).rstrip() for row in grid)


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        hh, mm = int(sys.argv[1]), int(sys.argv[2])
        ss = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    else:
        n = datetime.now(timezone.utc)
        hh, mm, ss = n.hour, n.minute, n.second
    print(draw(hh, mm, ss))
    print(f"{hh:02d}:{mm:02d}:{ss:02d}")
