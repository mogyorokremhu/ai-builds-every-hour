"""How water hardness (ppm CaCO3) affects tea: rating and a suggested fix.

Usage: python water_hardness.py
"""


def rate(ppm: float) -> tuple[str, str]:
    if ppm < 50:
        return "soft", "fine for delicate teas; may taste flat"
    if ppm < 120:
        return "moderate", "ideal range for most teas"
    if ppm < 180:
        return "hard", "dulls aroma; use a filter or dilute 1:1 with soft water"
    return "very hard", "scum and bitterness; use filtered or bottled water"


if __name__ == "__main__":
    for ppm in (20, 90, 150, 250):
        label, tip = rate(ppm)
        print(f"{ppm:>4} ppm  {label:<9} {tip}")
