"""Mixed-strategy solution of a 2x2 zero-sum game (row player's payoffs)."""
from fractions import Fraction


def solve_2x2(a, b, c, d):
    """Matrix [[a,b],[c,d]]. Returns (p_row_plays_first, q_col_plays_first, value)."""
    # saddle point check
    maximin = max(min(a, b), min(c, d))
    minimax = min(max(a, c), max(b, d))
    if maximin == minimax:
        p = Fraction(1) if min(a, b) == maximin else Fraction(0)
        q = Fraction(1) if max(a, c) == minimax else Fraction(0)
        return p, q, Fraction(maximin)
    den = Fraction(a - b - c + d)
    p = (d - c) / den
    q = (d - b) / den
    return p, q, (a * d - b * c) / den


if __name__ == "__main__":
    for m in [(1, -1, -1, 1), (2, -1, -3, 4), (3, 1, 2, 4)]:
        p, q, v = solve_2x2(*m)
        print(f"{m}: row p={p}, col q={q}, value={v}")
