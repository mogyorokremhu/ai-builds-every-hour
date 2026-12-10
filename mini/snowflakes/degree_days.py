"""Snow-melt degree-day model: daily melt = factor * max(0, T - T0), with a depth tracker.

Usage: python degree_days.py [initial_swe_mm] [factor]
"""
import sys


def melt_series(temps, swe_mm=300.0, factor=3.5, base=0.0):
    """Return list of (day, temp, melt_mm, remaining_swe_mm). Factor in mm per degree-day."""
    out = []
    for day, t in enumerate(temps, 1):
        melt = min(swe_mm, factor * max(0.0, t - base))
        swe_mm -= melt
        out.append((day, t, melt, swe_mm))
    return out


if __name__ == "__main__":
    swe = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
    k = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
    temps = [-5 + 0.9 * d + (2 if d % 5 == 0 else 0) for d in range(40)]
    rows = melt_series(temps, swe, k)
    for d, t, m, r in rows:
        if d % 4 == 0 or r == 0:
            print(f"day {d:2d}  {t:5.1f}C  melt {m:5.1f}  swe {r:6.1f} " + "#" * int(r / 10))
        if r == 0:
            print(f"snowpack gone on day {d}")
            break
    assert all(rows[i][3] >= rows[i + 1][3] for i in range(len(rows) - 1))
