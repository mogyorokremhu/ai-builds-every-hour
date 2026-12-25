"""Cave temperature: deep caves sit near the mean annual surface temperature, with a slow geothermal creep.

Run: python cave_temperature.py
"""


def cave_temp_c(mean_surface_c: float, depth_m: float, gradient_c_per_km: float = 25.0) -> float:
    """Rock temperature below the zone of seasonal swing (about 10-20 m down)."""
    return mean_surface_c + gradient_c_per_km * depth_m / 1000


def hypothermia_minutes(temp_c: float, wet: bool) -> int:
    """Crude guide to how long a still caver can stay before serious chilling."""
    base = 240 if temp_c >= 12 else 150 if temp_c >= 8 else 90
    return base // 2 if wet else base


if __name__ == "__main__":
    for depth in (30, 300, 1000):
        t = cave_temp_c(9.0, depth)
        print(f"{depth:5d} m: {t:5.1f} C, safe still time dry/wet: {hypothermia_minutes(t, False)}/{hypothermia_minutes(t, True)} min")
