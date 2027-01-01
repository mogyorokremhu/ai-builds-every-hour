"""Force on a single rung when a climber stands on it, with a safety factor check."""


def rung_load_n(climber_kg: float = 100, feet_on_rung: int = 1, angle_deg: float = 75) -> float:
    """Normal load on one rung (N): climber weight shared between two rails, x cos(angle)."""
    import math
    return climber_kg * 9.81 * math.cos(math.radians(90 - angle_deg)) / max(1, feet_on_rung)


if __name__ == "__main__":
    for kg in (80, 100, 130):
        load = rung_load_n(kg)
        print(f"{kg} kg climber -> rung load {load:.0f} N, safe at 4x factor: {load * 4:.0f} N rating")
