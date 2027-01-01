"""Triangular numbers on the rods: add 1, 2, 3 ... in turn and watch which rods carry."""


def triangular_with_carries(n: int) -> list[tuple[int, int, int]]:
    """Return (k, running total, carry rods touched) for k = 1..n."""
    total, out = 0, []
    for k in range(1, n + 1):
        before = str(total).zfill(len(str(total + k)))
        total += k
        after = str(total)
        changed = sum(1 for x, y in zip(before, after) if x != y)
        out.append((k, total, changed))
    return out


if __name__ == "__main__":
    rows = triangular_with_carries(14)
    assert rows[-1][1] == 14 * 15 // 2
    assert [r[1] for r in rows[:5]] == [1, 3, 6, 10, 15]
    for k, t, c in rows:
        print(f"+{k:2d} -> {t:3d}  rods changed {c}")
    print("ok")
