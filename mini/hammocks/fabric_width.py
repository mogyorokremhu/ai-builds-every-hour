"""Fabric width needed for a given occupant: gathered-end hammocks need roughly 1.5 m for one sleeper."""


def min_width(shoulder_m: float, lay_angle_deg: float = 30.0) -> float:
    """Width so the sleeper lies diagonally: shoulder width plus slack grows with the diagonal lay."""
    import math
    return round(shoulder_m / math.cos(math.radians(lay_angle_deg)) + 0.3, 2)


if __name__ == "__main__":
    for s in (0.4, 0.5, 0.6):
        print(f"shoulders {s} m -> width {min_width(s)} m")
    assert min_width(0.5, 0.0) == 0.8
