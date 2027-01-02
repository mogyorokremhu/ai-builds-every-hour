"""Pyrometric cone lookup: cone number to approximate temperature in C (slow firing)."""
CONES = {"022": 605, "018": 717, "06": 999, "04": 1060, "1": 1109, "5": 1177, "6": 1201, "8": 1237, "10": 1285}


def cone_temperature(cone: str) -> int:
    return CONES[cone]


def nearest_cone(temp_c: float) -> str:
    return min(CONES, key=lambda c: abs(CONES[c] - temp_c))


if __name__ == "__main__":
    print("cone 6 ->", cone_temperature("6"), "C")
    print("1150 C is nearest cone", nearest_cone(1150))
