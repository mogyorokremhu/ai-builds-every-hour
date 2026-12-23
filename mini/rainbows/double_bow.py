"""Alexander's dark band: the gap between the primary (42 deg) and secondary (51 deg) bows."""


def secondary_radius(primary: float = 42.0, secondary: float = 51.0) -> tuple[float, float]:
    """Return (primary, secondary) radii; the dark band sits between them."""
    return primary, secondary


if __name__ == "__main__":
    p, s = secondary_radius()
    print(f"Primary {p} deg (red outside), secondary {s} deg (red inside); dark band width {s - p} deg")
    print("Colour order flips in the secondary bow: violet outside, red inside.")
