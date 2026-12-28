"""Steam timing: when to vent steam based on loaf weight and oven type."""
import sys


def steam_minutes(weight_g: float, dutch_oven: bool = True) -> int:
    """Minutes of steam before venting (lid off / steam tray out)."""
    base = 15 + (weight_g - 500) / 100 * 2
    return round(base if dutch_oven else base * 0.8)


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 800
    print(f"{w:.0f} g loaf: dutch oven {steam_minutes(w)} min, open oven {steam_minutes(w, False)} min")
