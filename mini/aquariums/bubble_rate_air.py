"""Air-stone / sponge-filter airflow sizing."""
from __future__ import annotations


def airflow_needed_lph(tank_litres: float, lph_per_litre: float = 3.0) -> float:
    """Litres of air per hour wanted for general aeration."""
    return tank_litres * lph_per_litre


def pump_depth_derate(rated_lph: float, depth_cm: float) -> float:
    """Rough output after back-pressure (about 1% lost per 2 cm of water)."""
    return rated_lph * max(0.0, 1 - depth_cm / 200)


def stones_needed(tank_litres: float, rated_lph: float, depth_cm: float, per_stone_lph: float = 60.0) -> int:
    got = pump_depth_derate(rated_lph, depth_cm)
    need = airflow_needed_lph(tank_litres)
    if got <= 0:
        raise ValueError("pump cannot reach this depth")
    return max(1, round(min(need, got) / per_stone_lph))


if __name__ == "__main__":
    print(f"100 L tank needs {airflow_needed_lph(100):.0f} L/h")
    print(f"120 L/h pump at 50 cm gives {pump_depth_derate(120, 50):.0f} L/h")
    print(f"stones: {stones_needed(100, 120, 50)}")
