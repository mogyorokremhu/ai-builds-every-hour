"""Distance between two rows: total place displacement and the fewest adjacent swaps between them."""


def displacement(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    """Sum over bells of |place in a - place in b|."""
    pb = {bell: i for i, bell in enumerate(b)}
    return sum(abs(i - pb[bell]) for i, bell in enumerate(a))


def swap_distance(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    """Minimum adjacent swaps turning a into b (Kendall tau distance)."""
    pb = {bell: i for i, bell in enumerate(b)}
    seq = [pb[x] for x in a]
    return sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq)) if seq[i] > seq[j])


if __name__ == "__main__":
    r, q = (1, 2, 3, 4), (4, 3, 2, 1)
    assert swap_distance(r, q) == 6 and displacement(r, q) == 8
    assert swap_distance(r, r) == 0
    assert swap_distance((2, 1, 3, 4), r) == 1
    print(swap_distance(r, q), displacement(r, q))
