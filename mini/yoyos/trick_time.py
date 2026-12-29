"""How many sleeper seconds a trick budget allows: spin time shrinks as tricks eat energy.

Usage: python trick_time.py [spin_rps] [decay_per_s] [cost_per_trick_rps] [tricks]
"""
import sys


def sleeper_time(spin: float, decay: float, cost: float, tricks: int, floor: float = 5.0) -> float:
    """Seconds until spin (rev/s) drops under `floor`, with exponential decay and per-trick cost."""
    spin -= cost * tricks
    t = 0.0
    while spin > floor and t < 600:
        spin *= 1.0 - decay * 0.1
        t += 0.1
    return t


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    spin, decay, cost = (a + [60, 0.04, 2.0][len(a):])[:3]
    for n in range(0, 6):
        print(f"{n} tricks: {sleeper_time(spin, decay, cost, n):6.1f} s")


if __name__ == "__main__":
    main()
