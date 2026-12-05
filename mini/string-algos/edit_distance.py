"""Levenshtein distance with an edit script (operations to turn a into b)."""


def edit_script(a: str, b: str) -> tuple[int, list[str]]:
    n, m = len(a), len(b)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        d[i][0] = i
    for j in range(m + 1):
        d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1,
                          d[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    ops: list[str] = []
    i, j = n, m
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                ops.append(f"sub {a[i-1]}->{b[j-1]}")
            i -= 1; j -= 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            ops.append(f"del {a[i-1]}"); i -= 1
        else:
            ops.append(f"ins {b[j-1]}"); j -= 1
    return d[n][m], ops[::-1]


if __name__ == "__main__":
    dist, ops = edit_script("kitten", "sitting")
    print(dist, ops)
    assert dist == 3
