"""Pick a rib count and report the panel arc width at the rim."""
import math


def panel_width(radius: float, ribs: int) -> float:
    """Straight chord between adjacent rib tips."""
    return 2 * radius * math.sin(math.pi / ribs)


if __name__ == "__main__":
    for n in (6, 8, 10, 16):
        print(f"{n:2d} ribs, r=0.6 m: panel chord {panel_width(0.6, n) * 100:.1f} cm")
