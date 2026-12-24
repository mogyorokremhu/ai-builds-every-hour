"""Equation of time and solar declination: the two curves that draw the analemma. Standard library only."""
import math


def equation_of_time(day_of_year: int) -> float:
    """Minutes the true Sun runs ahead of the mean Sun (Spencer-style approximation)."""
    b = 2 * math.pi * (day_of_year - 81) / 364
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


def declination(day_of_year: int) -> float:
    """Solar declination in degrees."""
    return 23.44 * math.sin(2 * math.pi * (day_of_year - 81) / 365)


if __name__ == "__main__":
    for d, name in [(44, "Feb 13"), (105, "Apr 15"), (166, "Jun 15"), (305, "Nov 1"), (356, "Dec 22")]:
        print(f"{name}: EoT {equation_of_time(d):+6.1f} min, declination {declination(d):+6.2f} deg")
    assert equation_of_time(44) < -12 and equation_of_time(305) > 14
    assert abs(equation_of_time(105)) < 1.5 and abs(declination(81)) < 0.5
    assert declination(172) > 23 and declination(355) < -23
    print("ok")
