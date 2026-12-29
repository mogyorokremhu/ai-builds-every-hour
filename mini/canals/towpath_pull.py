"""Towpath horse pull: drag of a barge at walking speed and how many horses a boat needs."""
from __future__ import annotations


def drag_force(speed: float, wetted_area: float, cd: float = 0.004, density: float = 1000.0) -> float:
    """Skin-friction style drag in newtons at `speed` m/s."""
    return 0.5 * density * cd * wetted_area * speed * speed


def horses_needed(speed: float, wetted_area: float, pull_per_horse: float = 700.0) -> int:
    """Whole horses needed to hold `speed` (a canal horse sustains ~700 N)."""
    f = drag_force(speed, wetted_area)
    return int(-(-f // pull_per_horse))


def main() -> None:
    area = 38 * 5.0 + 2 * 38 * 0.9  # bottom + two sides
    for v in (0.8, 1.2, 1.6, 2.0):
        print(f"{v:.1f} m/s: {drag_force(v, area):7.0f} N -> {horses_needed(v, area)} horse(s)")


if __name__ == "__main__":
    main()
