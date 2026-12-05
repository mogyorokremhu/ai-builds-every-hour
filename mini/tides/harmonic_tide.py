"""Harmonic tide prediction: h(t) = Z0 + sum A_i cos(w_i t - phase_i).

Run: python harmonic_tide.py [hours]
"""
import math
import sys

# name: (speed in degrees/hour, amplitude in metres, phase lag in degrees)
CONSTITUENTS = {
    "M2": (28.9841042, 1.20, 40.0),
    "S2": (30.0, 0.40, 75.0),
    "N2": (28.4397295, 0.25, 20.0),
    "K1": (15.0410686, 0.18, 200.0),
    "O1": (13.9430356, 0.12, 180.0),
}
MEAN_LEVEL = 2.0


def height(t_hours: float) -> float:
    """Tide height in metres at t_hours after the reference epoch."""
    h = MEAN_LEVEL
    for speed, amp, phase in CONSTITUENTS.values():
        h += amp * math.cos(math.radians(speed * t_hours - phase))
    return h


def chart(hours: int = 48, step: float = 1.0, width: int = 50) -> str:
    """ASCII bar chart of tide height."""
    lo, hi = MEAN_LEVEL - 2.2, MEAN_LEVEL + 2.2
    rows = []
    t = 0.0
    while t <= hours:
        h = height(t)
        n = max(0, int((h - lo) / (hi - lo) * width))
        rows.append(f"{t:5.1f}h {h:5.2f}m |{'#' * n}")
        t += step
    return "\n".join(rows)


def high_waters(hours: int = 48, step: float = 0.1):
    """Times of local maxima."""
    out = []
    n = int(hours / step)
    vals = [height(i * step) for i in range(n + 1)]
    for i in range(1, n):
        if vals[i - 1] < vals[i] >= vals[i + 1]:
            out.append((round(i * step, 1), round(vals[i], 2)))
    return out


if __name__ == "__main__":
    span = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    print(chart(span))
    print("High waters:", high_waters(span))
