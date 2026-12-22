"""How much molten glass to gather for a blown cylinder or sphere (wall thickness model)."""
from __future__ import annotations
import math

DENSITY_G_CM3 = 2.5  # soda-lime glass


def sphere_shell_volume(outer_d_cm: float, wall_cm: float) -> float:
    """Glass volume (cm^3) of a hollow sphere."""
    r = outer_d_cm / 2
    return 4 / 3 * math.pi * (r**3 - (r - wall_cm) ** 3)


def cylinder_shell_volume(outer_d_cm: float, height_cm: float, wall_cm: float, closed_bottom: bool = True) -> float:
    """Glass volume (cm^3) of a tube/vase, optionally with a closed base of equal thickness."""
    r = outer_d_cm / 2
    side = math.pi * height_cm * (r**2 - (r - wall_cm) ** 2)
    base = math.pi * r**2 * wall_cm if closed_bottom else 0.0
    return side + base


def gather_weight_g(volume_cm3: float, loss_pct: float = 15.0) -> float:
    """Grams to gather, adding a loss allowance for the punty/blowpipe and jacks."""
    return volume_cm3 * DENSITY_G_CM3 * (1 + loss_pct / 100)


if __name__ == "__main__":
    v = sphere_shell_volume(10, 0.3)
    print(f"10 cm ornament, 3 mm wall: {v:.1f} cm^3 -> gather {gather_weight_g(v):.0f} g")
    v = cylinder_shell_volume(8, 20, 0.4)
    print(f"8x20 cm vase, 4 mm wall: {v:.1f} cm^3 -> gather {gather_weight_g(v):.0f} g")
