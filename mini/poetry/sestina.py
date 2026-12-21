"""Sestina end-word rotation: prints the six end-word orders for the six stanzas plus the envoi.

Each stanza's end words follow the retrogradatio cruciata: the previous order 1 2 3 4 5 6
becomes 6 1 5 2 4 3. The 3-line envoi holds two end words per line.
Usage: python sestina.py [word1 ... word6]
"""
import sys

DEFAULT = ["moon", "salt", "road", "glass", "bread", "rain"]


def next_order(order: list[int]) -> list[int]:
    """Apply the sestina permutation: last, first, second-last, second, ..."""
    out: list[int] = []
    lo, hi = 0, len(order) - 1
    while lo <= hi:
        out.append(order[hi])
        hi -= 1
        if lo <= hi:
            out.append(order[lo])
            lo += 1
    return out


def stanza_orders() -> list[list[int]]:
    orders = [[1, 2, 3, 4, 5, 6]]
    for _ in range(5):
        orders.append(next_order(orders[-1]))
    return orders


def envoi(words: list[str]) -> list[str]:
    """Traditional envoi: lines contain (2,5), (4,3), (6,1) with the other word mid-line."""
    pairs = [(2, 5), (4, 3), (6, 1)]
    return [f"... {words[a - 1]} ... {words[b - 1]}" for a, b in pairs]


def main() -> None:
    words = sys.argv[1:7] if len(sys.argv) >= 7 else DEFAULT
    for n, order in enumerate(stanza_orders(), 1):
        print(f"Stanza {n}: " + " ".join(f"{words[i - 1]:>6}" for i in order))
    print("Envoi:")
    for line in envoi(words):
        print("  " + line)
    # After six rotations the order returns to the start: sanity check.
    assert next_order(stanza_orders()[-1]) == [1, 2, 3, 4, 5, 6]


if __name__ == "__main__":
    main()
