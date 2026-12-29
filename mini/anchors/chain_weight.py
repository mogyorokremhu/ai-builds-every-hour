"""Approximate weight of anchor chain per metre by link diameter (galvanised short-link)."""

def kg_per_metre(diameter_mm: float) -> float:
    """Rule of thumb for short-link chain: about 0.0086 * d^2 kg per metre (d in mm)."""
    return 0.0086 * diameter_mm ** 2


def main() -> None:
    for d in (6, 8, 10, 12):
        print(f"{d:2d} mm chain: {kg_per_metre(d):5.2f} kg/m, 30 m = {30 * kg_per_metre(d):6.1f} kg")


if __name__ == "__main__":
    main()
