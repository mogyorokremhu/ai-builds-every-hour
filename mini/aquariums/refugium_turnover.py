"""Refugium sizing: how much macroalgae nitrate uptake offsets a tank's daily nitrate production."""


def nitrate_uptake_mg_per_day(algae_grams: float, growth_pct_per_day: float = 8.0, nitrogen_pct_dry: float = 2.5, dry_fraction: float = 0.1) -> float:
    """Nitrate-N removed per day by growing macroalgae (wet grams grown * dry fraction * N content), as mg NO3."""
    grown_wet = algae_grams * growth_pct_per_day / 100
    n_mg = grown_wet * dry_fraction * nitrogen_pct_dry / 100 * 1000
    return n_mg * 62 / 14  # N -> NO3


def algae_needed_grams(nitrate_mg_per_day: float, growth_pct_per_day: float = 8.0, **kw) -> float:
    """Wet grams of algae needed to absorb a given daily nitrate load."""
    per_gram = nitrate_uptake_mg_per_day(1.0, growth_pct_per_day, **kw)
    return nitrate_mg_per_day / per_gram


def harvest_grams(algae_grams: float, growth_pct_per_day: float, days: int) -> float:
    """Grams to prune after `days` so the culture returns to its starting mass."""
    return algae_grams * ((1 + growth_pct_per_day / 100) ** days - 1)


if __name__ == "__main__":
    load = 120.0  # mg NO3/day from a stocked 200 L tank
    need = algae_needed_grams(load)
    print(f"{load} mg NO3/day needs ~{need:.0f} g algae; prune {harvest_grams(need, 8, 7):.0f} g weekly")
