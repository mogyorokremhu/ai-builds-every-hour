"""Underside wind chill: heat loss through a single fabric layer versus wind speed."""


def heat_loss_w(temp_c: float, skin_c: float = 33.0, wind_ms: float = 1.0,
                area_m2: float = 1.6, r_fabric: float = 0.02) -> float:
    """Watts lost through the hammock bottom; convective coefficient grows with wind."""
    h = 5.7 + 3.8 * wind_ms
    u = 1 / (1 / h + r_fabric)
    return round(u * area_m2 * (skin_c - temp_c), 1)


if __name__ == "__main__":
    for w in (0, 2, 5, 8):
        print(f"{w} m/s at 10C: {heat_loss_w(10, wind_ms=w)} W")
