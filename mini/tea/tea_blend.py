"""Blend two teas by weight and estimate the blend's caffeine and brewing temperature.

Usage: python tea_blend.py
"""
TEAS = {  # caffeine mg per gram of leaf, brew temp C
    "green": (25, 80), "black": (40, 95), "oolong": (30, 90), "white": (20, 80), "pu-erh": (35, 95),
}


def blend(a: str, grams_a: float, b: str, grams_b: float) -> dict:
    total = grams_a + grams_b
    caf = (TEAS[a][0] * grams_a + TEAS[b][0] * grams_b) / total
    temp = (TEAS[a][1] * grams_a + TEAS[b][1] * grams_b) / total
    return {"grams": total, "caffeine_mg_per_g": round(caf, 1), "brew_temp_c": round(temp)}


if __name__ == "__main__":
    for combo in [("green", 3, "black", 1), ("oolong", 2, "pu-erh", 2), ("white", 1, "green", 1)]:
        print(combo, blend(*combo))
