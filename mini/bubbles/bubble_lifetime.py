"""Estimate how long a floating soap bubble lasts as its film drains and evaporates."""


def lifetime_s(radius_mm: float, humidity: float, film_um: float = 1.0) -> float:
    """Rough lifetime: film volume / evaporation rate. Evaporation scales with area and (1 - humidity)."""
    area_mm2 = 4 * 3.14159265 * radius_mm ** 2
    volume_mm3 = area_mm2 * 2 * film_um / 1000  # two surfaces, thickness in mm
    rate = 0.0002 * area_mm2 * max(1 - humidity, 0.02)  # mm^3 per second
    return volume_mm3 / rate


if __name__ == "__main__":
    for h in (0.3, 0.6, 0.9):
        print(f"humidity {h:.0%}: 20mm bubble lasts ~{lifetime_s(20, h):.0f}s")
    assert lifetime_s(20, 0.9) > lifetime_s(20, 0.3)
