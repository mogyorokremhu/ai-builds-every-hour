"""Fishless cycling: pure-ammonia dose to reach a target ppm, and re-dose after nitrite clears."""


def ammonia_ml(tank_litres: float, target_ppm: float, strength_pct: float = 5.0) -> float:
    """Millilitres of household ammonia (strength % w/v) to reach `target_ppm` NH3/NH4 total.

    1 ppm = 1 mg/L; a strength_pct % solution holds strength_pct * 10 mg per mL.
    """
    if strength_pct <= 0:
        raise ValueError("strength must be positive")
    return tank_litres * target_ppm / (strength_pct * 10)


def redose_needed(current_ppm: float, target_ppm: float, tank_litres: float, strength_pct: float = 5.0) -> float:
    """Top-up volume (mL) to bring ammonia back up to the target."""
    return max(0.0, ammonia_ml(tank_litres, target_ppm - current_ppm, strength_pct)) if current_ppm < target_ppm else 0.0


def cycle_done(ammonia_ppm: float, nitrite_ppm: float, nitrate_ppm: float) -> bool:
    """Classic rule: 2 ppm ammonia fully processed to 0/0 within 24 h and nitrate present."""
    return ammonia_ppm == 0 and nitrite_ppm == 0 and nitrate_ppm > 0


if __name__ == "__main__":
    print(f"100 L tank, 2 ppm with 5% ammonia: {ammonia_ml(100, 2):.2f} mL")
    print(f"Top up from 0.5 to 2 ppm: {redose_needed(0.5, 2, 100):.2f} mL")
    print("Cycle done?", cycle_done(0, 0, 20))
