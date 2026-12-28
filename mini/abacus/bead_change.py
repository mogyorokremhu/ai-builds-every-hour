"""Make change with the fewest beads: greedy over rod values 1, 2, 5 per decade (a soroban-style coin set)."""


def change(amount: int, coins=(500, 200, 100, 50, 20, 10, 5, 2, 1)) -> dict[int, int]:
    out = {}
    for c in coins:
        k, amount = divmod(amount, c)
        if k:
            out[c] = k
    return out


if __name__ == "__main__":
    print(change(388))
