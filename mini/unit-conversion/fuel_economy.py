"""Fuel economy: mpg (US/UK), km/L, L/100km."""
US_GAL_L, UK_GAL_L, MILE_KM = 3.785411784, 4.54609, 1.609344


def mpg_us_to_l100(mpg: float) -> float:
    return 100 * US_GAL_L / (mpg * MILE_KM)


def mpg_uk_to_l100(mpg: float) -> float:
    return 100 * UK_GAL_L / (mpg * MILE_KM)


def l100_to_mpg_us(l100: float) -> float:
    return 100 * US_GAL_L / (l100 * MILE_KM)


def kmpl_to_l100(kmpl: float) -> float:
    return 100 / kmpl


if __name__ == "__main__":
    print(round(mpg_us_to_l100(30), 2), round(mpg_uk_to_l100(30), 2), round(l100_to_mpg_us(6), 1))
