"""Analemma: (equation of time, declination) points through the year."""
import math
from equation_of_time import equation_of_time


def declination(day_of_year: int) -> float:
    return -23.44 * math.cos(math.radians(360 / 365 * (day_of_year + 10)))


def analemma(step: int = 30):
    return [(d, equation_of_time(d), declination(d)) for d in range(1, 366, step)]


if __name__ == "__main__":
    print("day   EoT(min)  decl(deg)")
    for d, e, dec in analemma():
        print(f"{d:3}  {e:+8.1f}  {dec:+8.2f}")
