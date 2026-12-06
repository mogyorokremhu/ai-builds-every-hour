"""Van Eck's sequence: distance since the previous value last appeared."""


def van_eck(n: int) -> list[int]:
    seq, last = [0], {}
    for i in range(n - 1):
        v = seq[i]
        seq.append(i - last[v] if v in last else 0)
        last[v] = i
    return seq


if __name__ == "__main__":
    assert van_eck(12) == [0, 0, 1, 0, 2, 0, 2, 2, 1, 6, 0, 5]
    s = van_eck(5000)
    assert len(set(s)) > 500  # seems to visit many distinct values
    print(s[:20])
