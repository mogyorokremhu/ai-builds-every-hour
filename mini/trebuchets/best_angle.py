"""Find the release angle that maximises range for a given launch height (golden-section search)."""
import math
from range import flight


def best_angle(v: float, h: float) -> float:
    lo, hi, phi = 1.0, 89.0, (math.sqrt(5) - 1) / 2
    while hi - lo > 1e-6:
        a, b = hi - phi * (hi - lo), lo + phi * (hi - lo)
        if flight(v, a, h)[0] < flight(v, b, h)[0]:
            lo = a
        else:
            hi = b
    return (lo + hi) / 2


if __name__ == "__main__":
    for h in (0, 5, 20):
        a = best_angle(30, h)
        print(f"h={h:>2} m: best {a:5.2f} deg, range {flight(30, a, h)[0]:6.1f} m")
