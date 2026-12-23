"""Approximate pyrometric cone to peak temperature (C, slow ~60 C/h ramp)."""

CONES = {"06": 999, "05": 1046, "04": 1060, "03": 1101, "02": 1120, "01": 1137,
         "1": 1154, "3": 1168, "4": 1186, "5": 1196, "6": 1222, "8": 1263, "10": 1285}


def cone_temp(cone: str) -> int:
    key = cone.lstrip("0") if not cone.startswith("0") else cone
    if key not in CONES:
        raise KeyError(f"unknown cone: {cone}")
    return CONES[key]


def nearest_cone(temp_c: float) -> str:
    return min(CONES, key=lambda c: abs(CONES[c] - temp_c))


if __name__ == "__main__":
    print("Cone 6 ->", cone_temp("6"), "C; 1050 C is near cone", nearest_cone(1050))
