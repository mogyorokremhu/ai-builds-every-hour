"""Napier's bones: multiply a number by a single digit by adding diagonals of the rods."""


def rod(d: int) -> list[tuple[int, int]]:
    """Rod for digit d: nine cells of (tens, units) of d*1..d*9."""
    return [divmod(d * k, 10) for k in range(1, 10)]


def multiply(n: int, k: int) -> int:
    """Multiply n by single digit k (1-9) using diagonal sums of the rods."""
    if not 1 <= k <= 9:
        raise ValueError("k must be 1..9")
    digits = [int(c) for c in str(n)]
    cells = [rod(d)[k - 1] for d in digits]  # (tens, units) per rod
    # diagonals: units of rod i adds with tens of rod i+1
    result: list[int] = []
    carry = 0
    for i in range(len(cells) - 1, -1, -1):
        total = cells[i][1] + (cells[i + 1][0] if i + 1 < len(cells) else 0) + carry
        result.append(total % 10)
        carry = total // 10
    total = cells[0][0] + carry
    result.append(total % 10)
    return int("".join(map(str, reversed(result))))


def show(n: int, k: int) -> str:
    out = []
    for d in str(n):
        t, u = rod(int(d))[k - 1]
        out.append(f"{t}/{u}")
    return " ".join(out)


if __name__ == "__main__":
    for n, k in ((425, 6), (9876, 9), (1, 7)):
        print(f"{n} x {k}: cells {show(n, k)} -> {multiply(n, k)}")
        assert multiply(n, k) == n * k
