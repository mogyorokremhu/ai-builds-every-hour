"""Volcanic Explosivity Index: classify an eruption by ejected volume (km^3)."""
import math

# (VEI, minimum bulk tephra volume in km^3, description)
LEVELS = [
    (0, 0.0, "effusive"), (1, 1e-5, "gentle"), (2, 1e-3, "explosive"),
    (3, 1e-2, "severe"), (4, 1e-1, "cataclysmic"), (5, 1.0, "paroxysmal"),
    (6, 10.0, "colossal"), (7, 100.0, "super-colossal"), (8, 1000.0, "mega-colossal"),
]


def vei(volume_km3: float) -> int:
    """Return VEI for a tephra volume; VEI >= 2 steps by a factor of 10 per level."""
    best = 0
    for level, lo, _ in LEVELS:
        if volume_km3 >= lo:
            best = level
    return best


def describe(volume_km3: float) -> str:
    v = vei(volume_km3)
    return f"VEI {v} ({LEVELS[v][2]})"


if __name__ == "__main__":
    for name, vol in [("Stromboli", 1e-4), ("St Helens 1980", 1.0), ("Pinatubo 1991", 10.0),
                      ("Tambora 1815", 150.0), ("Yellowstone (Huckleberry)", 2450.0)]:
        print(f"{name:28s} {vol:9.4g} km3 -> {describe(vol)}")
    assert vei(150) == 7 and vei(0.5) == 4 and math.isclose(LEVELS[5][1], 1.0)
