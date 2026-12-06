"""Print a simple daily tide table (highs/lows) from two constituents (M2 + S2).

Usage: python tide_table.py [days]
"""
import math
import sys

M2 = 28.9841042  # deg/hour
S2 = 30.0


def height(t_hours: float) -> float:
    """Tide height in metres at t hours from start."""
    return 2.0 + 1.5 * math.cos(math.radians(M2 * t_hours)) + 0.6 * math.cos(math.radians(S2 * t_hours))


def extremes(days: int = 2, step: float = 0.05) -> list[tuple[float, float, str]]:
    """Return (hour, height, 'HIGH'|'LOW') for every local extreme."""
    out = []
    n = int(days * 24 / step)
    prev, cur = height(0), height(step)
    for i in range(2, n):
        nxt = height(i * step)
        if cur > prev and cur >= nxt:
            out.append(((i - 1) * step, cur, "HIGH"))
        elif cur < prev and cur <= nxt:
            out.append(((i - 1) * step, cur, "LOW"))
        prev, cur = cur, nxt
    return out


def main() -> None:
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    print("day  time   kind  height(m)")
    for t, h, kind in extremes(days):
        d, hr = divmod(t, 24)
        print(f"{int(d) + 1:>3}  {int(hr):02d}:{int((hr % 1) * 60):02d}  {kind:<4}  {h:5.2f}")


if __name__ == "__main__":
    main()
