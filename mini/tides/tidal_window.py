"""Find windows when the tide is high enough to cross a sandbar.

Run: python tidal_window.py [required_height_m] [draught_m]
"""
import sys
from harmonic_tide import height

BAR_DEPTH_AT_ZERO = 0.0  # charted depth of the bar above datum


def windows(required: float, hours: int = 48, step: float = 0.05):
    """List (start, end) hours where height(t) >= required."""
    out, start = [], None
    n = int(hours / step)
    for i in range(n + 1):
        t = i * step
        ok = height(t) >= required
        if ok and start is None:
            start = t
        elif not ok and start is not None:
            out.append((round(start, 2), round(t, 2)))
            start = None
    if start is not None:
        out.append((round(start, 2), float(hours)))
    return out


if __name__ == "__main__":
    draught = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
    margin = 0.5
    need = float(sys.argv[1]) if len(sys.argv) > 1 else draught + margin + BAR_DEPTH_AT_ZERO
    print(f"Need {need:.2f} m of tide")
    for a, b in windows(need):
        print(f"  open {a:6.2f}h -> {b:6.2f}h  ({b - a:.2f} h)")
