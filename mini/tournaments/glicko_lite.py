"""Glicko-1 rating update: rating plus deviation, so uncertain players move faster."""
import math

Q = math.log(10) / 400


def g(rd: float) -> float:
    return 1 / math.sqrt(1 + 3 * Q * Q * rd * rd / math.pi ** 2)


def expect(r: float, rj: float, rdj: float) -> float:
    return 1 / (1 + 10 ** (-g(rdj) * (r - rj) / 400))


def update(r: float, rd: float, results: list[tuple[float, float, float]]) -> tuple[float, float]:
    """results: (opponent rating, opponent RD, score 0/0.5/1). Returns new (rating, RD)."""
    if not results:
        return r, rd
    d2_inv = Q * Q * sum(g(o) ** 2 * expect(r, rj, o) * (1 - expect(r, rj, o)) for rj, o, _ in results)
    d2 = 1 / d2_inv
    denom = 1 / rd ** 2 + 1 / d2
    new_r = r + Q / denom * sum(g(o) * (s - expect(r, rj, o)) for rj, o, s in results)
    return new_r, math.sqrt(1 / denom)


if __name__ == "__main__":
    # Classic worked example from Glickman's paper: expect about (1464, 151.4)
    r, rd = update(1500, 200, [(1400, 30, 1), (1550, 100, 0), (1700, 300, 0)])
    print(f"new rating {r:.1f}, RD {rd:.1f}")
    assert abs(r - 1464) < 1 and abs(rd - 151.4) < 0.5
