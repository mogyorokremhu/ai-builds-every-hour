"""Ideal tree spacing for a hammock of a given length and hang angle. Run: python tree_spacing.py."""
import math


def spacing(hammock_m: float, angle_deg: float = 30.0) -> float:
    """Horizontal distance between anchors for a hammock whose ridge is `hammock_m` long."""
    return hammock_m * math.cos(math.radians(angle_deg))


if __name__ == "__main__":
    for length in (3.0, 3.5, 4.0):
        print(f"{length} m hammock -> trees {spacing(length):.2f} m apart (30 deg)")
