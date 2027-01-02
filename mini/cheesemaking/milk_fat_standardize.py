"""Standardize milk fat with skim milk or cream (Pearson square)."""

def cream_to_add(milk_kg: float, milk_fat: float, cream_fat: float, target_fat: float) -> float:
    """kg of cream (cream_fat %) to add to milk (milk_fat %) to reach target_fat %."""
    if not cream_fat > target_fat > milk_fat:
        raise ValueError("need milk_fat < target_fat < cream_fat")
    return milk_kg * (target_fat - milk_fat) / (cream_fat - target_fat)


def skim_to_add(milk_kg: float, milk_fat: float, skim_fat: float, target_fat: float) -> float:
    """kg of skim milk to add to lower milk_fat to target_fat."""
    if not skim_fat < target_fat < milk_fat:
        raise ValueError("need skim_fat < target_fat < milk_fat")
    return milk_kg * (milk_fat - target_fat) / (target_fat - skim_fat)


if __name__ == "__main__":
    print(f"add {skim_to_add(100, 4.0, 0.05, 3.2):.2f} kg skim to 100 kg of 4.0% milk for 3.2%")
    print(f"add {cream_to_add(100, 3.0, 35, 3.5):.2f} kg cream to 100 kg of 3.0% milk for 3.5%")
    assert abs(cream_to_add(100, 3, 35, 3.5) - 1.5873) < 1e-3
    print("ok")
