"""Find the one counterfeit (lighter) coin among n using a balance scale."""


def find_fake(weights: list[int]) -> tuple[int, int]:
    """Return (index of lighter coin, number of weighings) by splitting in thirds."""
    idx = list(range(len(weights)))
    count = 0
    while len(idx) > 1:
        third = -(-len(idx) // 3)
        a, b, c = idx[:third], idx[third:2 * third], idx[2 * third:]
        count += 1
        sa, sb = sum(weights[i] for i in a), sum(weights[i] for i in b)
        idx = a if sa < sb else b if sb < sa else c
    return idx[0], count


if __name__ == "__main__":
    for n in (3, 9, 10, 27, 50):
        for pos in (0, n - 1):
            w = [10] * n
            w[pos] = 9
            print(f"n={n:2d} fake at {pos:2d} -> found {find_fake(w)}")
