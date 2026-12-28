"""Crust colour guess from oven temperature, sugar share and bake minutes (Maillard score 0-10)."""


def crust_score(temp_c: float, minutes: float, sugar_pct: float = 2.0) -> float:
    """Rough browning score: heat above 150 C, time, and sugar all push it up."""
    if temp_c < 0 or minutes < 0 or sugar_pct < 0:
        raise ValueError("inputs must be non-negative")
    heat = max(0.0, temp_c - 150) / 100
    raw = heat * (minutes / 10) * (1 + sugar_pct / 10) * 3
    return min(10.0, round(raw, 2))


def describe(score: float) -> str:
    for limit, name in ((2, "pale"), (4, "golden"), (6, "deep golden"), (8, "dark brown"), (10.01, "burnt")):
        if score < limit:
            return name
    return "burnt"


if __name__ == "__main__":
    assert crust_score(150, 30) == 0
    assert crust_score(230, 40) > crust_score(200, 40)
    assert crust_score(250, 120) == 10.0
    assert describe(0) == "pale" and describe(10) == "burnt"
    for t in (180, 220, 250):
        s = crust_score(t, 35, 3)
        print(t, "C ->", s, describe(s))
