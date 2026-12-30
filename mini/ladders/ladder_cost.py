"""Cost comparison of ladder materials per metre of working height."""
MATERIALS = {"wood": (9.0, 0.9), "aluminium": (14.0, 0.6), "fibreglass": (22.0, 1.0)}  # eur/m, kg/m


def cost(material: str, length_m: float) -> tuple[float, float]:
    """Return (price in EUR, weight in kg) for a ladder of the given length."""
    price, kg = MATERIALS[material]
    return round(price * length_m, 2), round(kg * length_m, 2)


if __name__ == "__main__":
    for m in MATERIALS:
        p, w = cost(m, 4)
        print(f"{m:10s} 4 m: {p:6.2f} EUR, {w:4.1f} kg")
