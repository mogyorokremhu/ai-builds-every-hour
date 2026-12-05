"""Prize-tier table for a pick-k-of-n lottery with an optional bonus ball."""
from math import comb


def tier_probability(n: int, k: int, m: int, bonus: bool) -> float:
    """P(match exactly m main numbers; bonus drawn from the n-k leftovers)."""
    main = comb(k, m) * comb(n - k, k - m) / comb(n, k)
    if m == k:
        return main if not bonus else 0.0
    # Bonus is one of the n-k numbers not in the main draw.
    p_bonus = (n - k - (k - m)) / (n - k)  # player's missed picks are among the n-k
    return main * (1 - p_bonus if bonus else p_bonus)


def table(n: int = 49, k: int = 6):
    rows = []
    for m in range(k, -1, -1):
        for bonus in (False, True):
            p = tier_probability(n, k, m, bonus)
            if p > 0:
                rows.append((m, bonus, p))
    return rows


if __name__ == "__main__":
    total = 0.0
    for m, bonus, p in table():
        total += p
        print(f"{m} + {'bonus' if bonus else '-----'}: 1 in {1 / p:,.0f}")
    print(f"total probability: {total:.6f}")
