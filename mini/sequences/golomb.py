"""Golomb's self-describing sequence: a(n) is how often n appears."""


def golomb(n: int) -> list[int]:
    """First n terms (1-indexed in the definition), a(1)=1."""
    a = [0, 1]
    for k in range(2, n + 1):
        a.append(1 + a[k - a[a[k - 1]]])
    return a[1 : n + 1]


if __name__ == "__main__":
    g = golomb(20)
    assert g == [1, 2, 2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8]
    big = golomb(2000)
    # n occurs a(n) times
    for v in range(1, 15):
        assert big.count(v) == big[v - 1]
    print(g)
