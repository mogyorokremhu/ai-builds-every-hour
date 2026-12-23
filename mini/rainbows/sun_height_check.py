"""Can you see a rainbow? The bow's top is 42 degrees minus the sun's elevation above the horizon."""


def bow_top_elevation(sun_elevation_deg: float, bow_radius: float = 42.0) -> float:
    """Elevation of the top of the primary bow (negative means hidden below the horizon)."""
    return bow_radius - sun_elevation_deg


if __name__ == "__main__":
    for sun in (0, 10, 20, 30, 42, 50):
        top = bow_top_elevation(sun)
        print(f"sun {sun:2d} deg -> bow top {top:5.1f} deg", "visible" if top > 0 else "hidden")
