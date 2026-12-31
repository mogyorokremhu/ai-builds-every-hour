"""Spectrum tint: mix channel intensities of an aquarium lamp and report colour temperature and an approximate RGB tint."""


def mix(white: float, blue: float, red: float) -> tuple[int, int, int]:
    """Approximate lamp RGB (0-255) from 0..1 channel levels: warm/cool white plus blue and red boosts."""
    for v in (white, blue, red):
        if not 0 <= v <= 1:
            raise ValueError("levels must be 0..1")
    r = 255 * min(1.0, 0.8 * white + red)
    g = 255 * min(1.0, 0.85 * white + 0.1 * blue)
    b = 255 * min(1.0, 0.9 * white + blue)
    return round(r), round(g), round(b)


def kelvin(white: float, blue: float, red: float) -> int:
    """Rough colour temperature: blue pulls up, red pulls down from a 6500 K white base."""
    return round(6500 + 9000 * blue / (white + 0.2) - 2500 * red / (white + 0.2))


def label(k: int) -> str:
    """Plain label for a colour temperature."""
    if k < 5000:
        return "warm"
    if k < 8000:
        return "neutral daylight"
    return "cool/actinic" if k < 14000 else "marine blue"


if __name__ == "__main__":
    for ch in ((1, 0, 0), (0.7, 0.4, 0.1), (0.4, 1, 0)):
        k = kelvin(*ch)
        print(ch, mix(*ch), k, label(k))
