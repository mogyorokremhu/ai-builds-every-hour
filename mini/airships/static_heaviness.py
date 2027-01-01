"""Static heaviness: how much an airship is heavy or light at mooring, and the dynamic lift needed to offset it."""


def heaviness(gross_lift_kg: float, empty_mass_kg: float, fuel_kg: float, payload_kg: float, ballast_kg: float = 0.0) -> float:
    """Positive = heavy (kg), negative = light."""
    return empty_mass_kg + fuel_kg + payload_kg + ballast_kg - gross_lift_kg


def dynamic_lift_angle(heavy_kg: float, airspeed_ms: float, lift_slope_area: float, rho: float = 1.225, g: float = 9.81) -> float:
    """Pitch angle (rad) needed to carry the heaviness with hull lift, small-angle model: L = q * S_eff * alpha."""
    if airspeed_ms <= 0 or lift_slope_area <= 0:
        raise ValueError("airspeed and lift_slope_area must be > 0")
    q = 0.5 * rho * airspeed_ms ** 2
    return heavy_kg * g / (q * lift_slope_area)


if __name__ == "__main__":
    h = heaviness(9000, 6200, 1500, 1500)
    print(f"heaviness {h:.0f} kg")
    for v in (15, 25):
        print(f"{v} m/s: pitch {dynamic_lift_angle(h, v, 120) * 57.2958:.2f} deg")
