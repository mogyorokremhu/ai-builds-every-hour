"""How much does the free centre space help? Compare line odds with and without it."""
from math import comb


def p_line(balls: int, needed: int, pool: int = 75) -> float:
    if balls < needed:
        return 0.0
    return comb(pool - needed, balls - needed) / comb(pool, balls)


if __name__ == "__main__":
    print("balls  centre-line(4 needed)  edge-line(5 needed)")
    for n in (10, 20, 30, 40):
        print(f"{n:>5}  {p_line(n, 4):>20.3%}  {p_line(n, 5):>18.3%}")
    for n in (10, 20, 30, 40):
        assert p_line(n, 4) > p_line(n, 5)
    print("ok")
