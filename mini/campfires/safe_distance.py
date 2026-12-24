"""Pick a safe distance for sitting and tents from a fire."""
from __future__ import annotations


def clear_radius_m(flame_height_m: float, windy: bool = False) -> float:
    """Radius to clear of leaves and grass: about 3x the flame height, at least 2 m; wider if windy."""
    r = max(2.0, 3 * flame_height_m)
    return round(r * (1.5 if windy else 1.0), 1)


def tent_distance_m(flame_height_m: float, windy: bool = False) -> float:
    """Tents (flammable nylon) sit at least 3 m beyond the cleared ring."""
    return round(clear_radius_m(flame_height_m, windy) + 3, 1)


if __name__ == "__main__":
    for h in (0.5, 1.0, 1.5):
        print(f"flames {h} m: clear {clear_radius_m(h)} m, windy {clear_radius_m(h, True)} m, tents {tent_distance_m(h)} m")
