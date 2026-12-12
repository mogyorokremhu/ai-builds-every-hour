"""Fewest stamps to make a postage amount from available denominations (DP)."""


def fewest(amount: int, denoms: list[int]) -> list[int] | None:
    best: list[list[int] | None] = [None] * (amount + 1)
    best[0] = []
    for a in range(1, amount + 1):
        for d in denoms:
            if d <= a and best[a - d] is not None:
                cand = best[a - d] + [d]
                if best[a] is None or len(cand) < len(best[a]):
                    best[a] = cand
    return sorted(best[amount], reverse=True) if best[amount] is not None else None


if __name__ == "__main__":
    for amt in (7, 23, 41):
        print(amt, "->", fewest(amt, [1, 5, 8, 20]))
    print(3, "->", fewest(3, [2, 5]))
