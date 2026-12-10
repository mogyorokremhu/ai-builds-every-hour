"""Gear train calculator: overall ratio and output speed for a chain of meshing gears."""
from fractions import Fraction


def train_ratio(stages: list[tuple[int, int]]) -> Fraction:
    """Each stage is (driver_teeth, driven_teeth); returns overall output/input speed ratio."""
    r = Fraction(1)
    for driver, driven in stages:
        r *= Fraction(driver, driven)
    return r


if __name__ == "__main__":
    # Two-stage reduction: 3:1 then 4:1 gives 12:1 (minute hand to hour hand).
    stages = [(10, 30), (8, 32)]
    ratio = train_ratio(stages)
    print("ratio:", ratio, "-> minute hand 1 rev/h gives hour hand", float(ratio), "rev/h")
    print("hour hand per day:", float(ratio) * 24, "revolutions")
