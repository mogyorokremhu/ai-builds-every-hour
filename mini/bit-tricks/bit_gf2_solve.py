"""Solve linear systems over GF(2) with each matrix row packed into one int (Gaussian elimination by XOR)."""


def solve(rows: list[int], rhs: list[int], ncols: int):
    """rows[i] bit j = coefficient of x_j. Returns one solution as a list of bits, or None."""
    eq = [(r, b) for r, b in zip(rows, rhs)]
    pivots: list[int] = []
    for col in range(ncols):
        pick = next((i for i in range(len(pivots), len(eq)) if eq[i][0] >> col & 1), None)
        if pick is None:
            continue
        k = len(pivots)
        eq[k], eq[pick] = eq[pick], eq[k]
        for i in range(len(eq)):
            if i != k and eq[i][0] >> col & 1:
                eq[i] = (eq[i][0] ^ eq[k][0], eq[i][1] ^ eq[k][1])
        pivots.append(col)
    if any(r == 0 and b for r, b in eq):
        return None
    x = [0] * ncols
    for k, col in enumerate(pivots):
        x[col] = eq[k][1]
    return x


if __name__ == "__main__":
    # x0^x1=1, x1^x2=0, x0^x2=1
    rows = [0b011, 0b110, 0b101]
    sol = solve(rows, [1, 0, 1], 3)
    print(sol)
    assert all(bin(r & sum(b << i for i, b in enumerate(sol))).count("1") % 2 == t for r, t in zip(rows, [1, 0, 1]))
    assert solve([0b11, 0b11], [0, 1], 2) is None
