"""Find the hours a launch ramp is usable: tide height above a minimum depth (sine-model tide)."""
import math

def tide_height(t_h: float, mean=2.0, amp=1.5, period=12.42, phase=0.0) -> float:
    return mean + amp * math.sin(2 * math.pi * (t_h - phase) / period)

def usable_windows(min_depth=1.2, step=0.25, hours=24.0):
    wins, start = [], None
    t = 0.0
    while t <= hours:
        ok = tide_height(t) >= min_depth
        if ok and start is None:
            start = t
        if not ok and start is not None:
            wins.append((start, t)); start = None
        t += step
    if start is not None:
        wins.append((start, hours))
    return wins

if __name__ == "__main__":
    for a, b in usable_windows():
        print(f"{a:5.2f}h - {b:5.2f}h")
