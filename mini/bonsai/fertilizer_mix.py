"""NPK feeding plan by season for a bonsai (growth, summer, autumn) with a dilution per litre of water."""
import sys

PLAN = {"spring": (10, 6, 6), "summer": (6, 6, 6), "autumn": (3, 10, 10), "winter": (0, 0, 0)}


def plan(season: str, grams_per_litre: float = 1.0) -> str:
    n, p, k = PLAN[season]
    if n == p == k == 0:
        return "winter: no feeding while dormant"
    return f"{season}: NPK {n}-{p}-{k}, dissolve {grams_per_litre:g} g per litre, every 2 weeks"


if __name__ == "__main__":
    s = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in PLAN else "spring"
    print(plan(s))
