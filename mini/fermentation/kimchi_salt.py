"""Salt needed for kimchi: cabbage brining plus seasoning paste.

Usage: python kimchi_salt.py [cabbage_kg]
"""
import sys


def kimchi_salt(cabbage_kg: float, brine_pct: float = 12.0, paste_salt_pct: float = 1.0) -> dict:
    """Return grams of salt for brining (water = 1 L per kg) and for seasoning."""
    brine_water_l = cabbage_kg * 1.0
    brine_salt = brine_water_l * 1000 * brine_pct / 100
    paste_salt = cabbage_kg * 1000 * paste_salt_pct / 100
    return {"brine_water_l": brine_water_l, "brine_salt_g": brine_salt, "paste_salt_g": paste_salt}


if __name__ == "__main__":
    kg = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    for k, v in kimchi_salt(kg).items():
        print(f"{k:>14}: {v:g}")
