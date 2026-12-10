"""Dye powder and water for a target depth of shade, as % owg (on weight of goods)."""


def dye_grams(fibre_g: float, shade_percent: float) -> float:
    """Dye powder needed: fibre weight times the shade percentage."""
    return fibre_g * shade_percent / 100


def water_litres(fibre_g: float, liquor_ratio: int = 30) -> float:
    """Bath volume from a liquor ratio (e.g. 30:1 = 30 litres per kg of fibre)."""
    return fibre_g / 1000 * liquor_ratio


def salt_grams(fibre_g: float, shade_percent: float) -> float:
    """Rule of thumb for reactive dyes: more salt for deeper shades."""
    per_litre = 20 if shade_percent < 1 else 40 if shade_percent < 3 else 60
    return per_litre * water_litres(fibre_g)


if __name__ == "__main__":
    for shade in (0.5, 2, 4):
        print(f"{shade:>4}% on 500 g: dye {dye_grams(500, shade):5.1f} g, "
              f"water {water_litres(500):.1f} L, salt {salt_grams(500, shade):.0f} g")
