"""Find the fewest stamps that add up to a postage amount from a set of denominations."""
from __future__ import annotations

import sys


def fewest_stamps(amount: int, denominations: list[int]) -> list[int] | None:
    """Return a minimal list of stamps summing to `amount` (cents), or None if impossible."""
    best: list[list[int] | None] = [None] * (amount + 1)
    best[0] = []
    for total in range(1, amount + 1):
        for d in denominations:
            if d <= total and best[total - d] is not None:
                cand = best[total - d] + [d]
                if best[total] is None or len(cand) < len(best[total]):
                    best[total] = cand
    result = best[amount]
    return sorted(result, reverse=True) if result is not None else None


def unreachable(denominations: list[int], limit: int = 200) -> list[int]:
    """Amounts up to `limit` that cannot be made."""
    return [a for a in range(1, limit + 1) if fewest_stamps(a, denominations) is None]


if __name__ == "__main__":
    denoms = [3, 5, 20, 50]
    amount = int(sys.argv[1]) if len(sys.argv) > 1 else 47
    print(f"{amount}c with {denoms}: {fewest_stamps(amount, denoms)}")
    print("cannot make:", unreachable(denoms, 20))
