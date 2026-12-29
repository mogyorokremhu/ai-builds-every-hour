"""Per-rung load and wall/foot reactions for a leaning ladder with a climber at fraction x of its length."""
import math


def reactions(angle_deg: float, climber_kg: float, x: float, ladder_kg: float = 10.0, g: float = 9.81):
    """Return (wall force N, floor normal N, friction needed N); wall is frictionless."""
    a = math.radians(angle_deg)
    wl, wc = ladder_kg * g, climber_kg * g
    wall = (wl / 2 + wc * x) / math.tan(a)
    return wall, wl + wc, wall


def rungs_carrying(rung_spacing_m: float, length_m: float, x: float) -> int:
    """Rungs between the foot and the climber's position."""
    return int(length_m * x // rung_spacing_m)


if __name__ == "__main__":
    for x in (0.25, 0.5, 0.9):
        w, n, f = reactions(75, 80, x)
        print(f"climber at {x:.0%}: wall {w:.0f} N, floor {n:.0f} N, friction needed {f:.0f} N "
              f"(mu >= {f / n:.2f}), rungs passed {rungs_carrying(0.3, 5, x)}")
