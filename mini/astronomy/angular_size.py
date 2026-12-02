"""Angular size / distance conversions for astronomical objects."""
import math

OBJECTS = {  # name: (diameter km, mean distance km)
    "Sun": (1_392_700, 149_597_870.7),
    "Moon": (3474.8, 384_400),
    "Jupiter": (139_820, 778_500_000),
    "Mars": (6779, 225_000_000),
}


def angular_diameter_arcsec(diameter: float, distance: float) -> float:
    return math.degrees(2 * math.atan(diameter / (2 * distance))) * 3600


def distance_for(diameter: float, arcsec: float) -> float:
    return diameter / (2 * math.tan(math.radians(arcsec / 3600) / 2))


if __name__ == "__main__":
    sun = angular_diameter_arcsec(*OBJECTS["Sun"])
    moon = angular_diameter_arcsec(*OBJECTS["Moon"])
    assert 1900 < sun < 1950 and 1800 < moon < 1900
    for n, (dia, dist) in OBJECTS.items():
        print(f"{n:8} {angular_diameter_arcsec(dia, dist):10.1f} arcsec")
    print(f"Moon/Sun ratio: {moon / sun:.3f}")
