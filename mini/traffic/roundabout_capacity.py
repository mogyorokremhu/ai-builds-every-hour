"""Single-lane roundabout entry capacity (simplified Siegloch/Harders form)."""
import math


def entry_capacity(circulating_vph: float, t_c: float = 4.1, t_f: float = 2.9) -> float:
    """Entry capacity veh/h: critical gap t_c and follow-up headway t_f in seconds."""
    q = circulating_vph / 3600.0
    if q == 0:
        return 3600.0 / t_f
    return q * math.exp(-q * t_c) / (1 - math.exp(-q * t_f)) * 3600.0


if __name__ == "__main__":
    for q in (0, 300, 600, 900, 1200):
        print(f"circulating {q:4d} veh/h -> entry capacity {entry_capacity(q):6.0f} veh/h")
