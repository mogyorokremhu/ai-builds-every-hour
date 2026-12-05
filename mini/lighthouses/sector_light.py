"""Sector lights: which colour does a boat see from a given bearing?"""

SECTORS = [  # (from_deg, to_deg, colour) as seen FROM the sea, bearing of the light from the boat reversed
    (0, 90, "white"),
    (90, 150, "red"),
    (150, 210, "white"),
    (210, 270, "green"),
    (270, 360, "white"),
]


def colour_at(bearing_from_light: float, sectors=SECTORS) -> str:
    """Colour seen by an observer located at `bearing_from_light` degrees from the light."""
    b = bearing_from_light % 360
    for lo, hi, colour in sectors:
        if lo <= b < hi:
            return colour
    return "dark"


def safe_channel(sectors=SECTORS):
    """Return the white sectors, i.e. safe approaches."""
    return [(lo, hi) for lo, hi, c in sectors if c == "white"]


if __name__ == "__main__":
    for b in range(0, 360, 30):
        print(f"{b:3d}° -> {colour_at(b)}")
    print("safe white sectors:", safe_channel())
