"""Heater sizing: watts needed to hold a tank above room temperature."""


def watts_needed(litres: float, room_c: float, target_c: float, w_per_litre_per_deg: float = 0.05) -> float:
    """Rule of thumb: ~0.05 W per litre per degree C of lift (well-insulated tank)."""
    return max(0.0, (target_c - room_c) * litres * w_per_litre_per_deg)


def pick_heater(watts: float, sizes=(25, 50, 75, 100, 150, 200, 300)) -> int:
    """Smallest standard heater at or above the requirement."""
    for s in sizes:
        if s >= watts:
            return s
    return sizes[-1]


if __name__ == "__main__":
    w = watts_needed(120, 18, 26)
    print(f"120 L, 18 -> 26 C: {w:.0f} W needed, buy a {pick_heater(w)} W heater")
