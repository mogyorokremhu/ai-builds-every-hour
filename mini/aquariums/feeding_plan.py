"""Feeding plan: daily food mass from fish biomass and the ammonia it adds."""


def daily_food_g(biomass_g: float, percent: float = 2.0) -> float:
    """Grams of food per day as a percentage of total fish body mass."""
    return biomass_g * percent / 100


def ammonia_mg(food_g: float, protein: float = 0.4) -> float:
    """Rough mg of total ammonia nitrogen produced per day (about 3% of protein fed)."""
    return food_g * protein * 0.03 * 1000


if __name__ == "__main__":
    f = daily_food_g(300)
    print(f"300 g of fish: {f:.1f} g food/day -> ~{ammonia_mg(f):.0f} mg TAN/day")
