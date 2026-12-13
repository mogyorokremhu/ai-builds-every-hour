"""Estimate whether a spice is still potent from its form and age in months."""
LIFE_MONTHS = {"whole": 48, "ground": 24, "leaf": 18, "blend": 18}


def potency(form: str, age_months: float) -> float:
    """Fraction of potency left, linear fade to 20% at the shelf-life limit then slower."""
    life = LIFE_MONTHS[form]
    if age_months <= life:
        return 1 - 0.8 * age_months / life
    return max(0.2 * life / age_months, 0.0)


if __name__ == "__main__":
    for form in LIFE_MONTHS:
        print(form, [f"{potency(form, m):.0%}" for m in (6, 12, 24, 48)])
