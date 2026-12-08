"""Pace counting: convert paces to metres and estimate distance on slopes."""
import sys


def metres(paces: int, pace_pair_m: float = 1.6) -> float:
    """Distance for a number of double-paces (pairs of steps)."""
    return paces * pace_pair_m


def slope_adjusted(pace_pair_m: float, slope_pct: float) -> float:
    """Pace length shrinks uphill and (slightly) downhill; simple empirical model."""
    return pace_pair_m * (1 - 0.004 * abs(slope_pct))


def paces_needed(distance_m: float, pace_pair_m: float = 1.6, slope_pct: float = 0.0) -> int:
    return round(distance_m / slope_adjusted(pace_pair_m, slope_pct))


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
    for s in (0, 5, 10, 20):
        print(f"{d:.0f} m at {s:>2}% slope: {paces_needed(d, 1.6, s)} double-paces")
