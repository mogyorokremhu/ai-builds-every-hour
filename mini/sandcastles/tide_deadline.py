"""How long until an incoming tide reaches a castle? Sinusoidal tide, simple Newton search."""
import math

def tide_height(t_h: float, mean: float = 2.0, amp: float = 1.5, period_h: float = 12.42, phase: float = 0.0) -> float:
    return mean + amp * math.sin(2 * math.pi * (t_h - phase) / period_h)

def time_until_reaches(level_m: float, t0: float = 0.0, step: float = 0.01, limit: float = 24.0, **kw):
    """First time after t0 the tide rises through level_m, or None."""
    t, prev = t0, tide_height(t0, **kw)
    while t < t0 + limit:
        t += step
        cur = tide_height(t, **kw)
        if prev < level_m <= cur:
            return t - t0
        prev = cur
    return None

if __name__ == "__main__":
    for lvl in (1.0, 2.5, 3.2, 4.0):
        r = time_until_reaches(lvl, t0=1.0)
        print(f"castle at {lvl} m:", "never flooded" if r is None else f"water arrives in {r:.2f} h")
