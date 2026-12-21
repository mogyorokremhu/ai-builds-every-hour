"""Freezing point depression of an ice cream mix (sugar and solutes lower it)."""

KF_WATER = 1.86  # K*kg/mol
SOLUTES = {  # name: molar mass g/mol, particles per formula unit
    "sucrose": (342.3, 1),
    "dextrose": (180.2, 1),
    "lactose": (342.3, 1),
    "salt": (58.44, 2),
}


def freezing_point(water_g: float, grams: dict[str, float]) -> float:
    """Return the mix's freezing point in deg C for the given grams of each solute."""
    moles = sum(g / SOLUTES[n][0] * SOLUTES[n][1] for n, g in grams.items())
    return -KF_WATER * moles / (water_g / 1000)


if __name__ == "__main__":
    mix = {"sucrose": 140, "lactose": 45, "salt": 1}
    print(f"mix freezes at {freezing_point(600, mix):.2f} C")
    print(f"with dextrose swapped for sucrose: {freezing_point(600, {'dextrose': 140, 'lactose': 45, 'salt': 1}):.2f} C")
