"""UV index exposure categories and rough safe-exposure time."""
BANDS = [(2, "low"), (5, "moderate"), (7, "high"), (10, "very high")]
MED_BY_SKIN = {1: 200, 2: 250, 3: 300, 4: 450, 5: 600, 6: 1000}  # J/m2 erythemal


def category(uv: float) -> str:
    for top, name in BANDS:
        if uv < top + 1:
            return name
    return "extreme"


def minutes_to_burn(uv: float, skin_type: int = 2) -> float:
    """Minutes until minimal erythema dose; 1 UVI = 0.025 W/m2."""
    return MED_BY_SKIN[skin_type] / (uv * 0.025) / 60 if uv > 0 else float("inf")


if __name__ == "__main__":
    assert category(1) == "low" and category(4) == "moderate"
    assert category(6) == "high" and category(9) == "very high"
    assert category(12) == "extreme"
    assert abs(minutes_to_burn(8, 2) - 20.83) < 0.1
    for u in (1, 4, 6, 9, 12):
        print(f"UVI {u:>2}: {category(u):<9} {minutes_to_burn(u):6.1f} min (type II)")
