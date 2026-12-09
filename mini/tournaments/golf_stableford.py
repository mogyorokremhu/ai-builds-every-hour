"""Stableford scoring and a tiny stroke-play vs Stableford comparison on a simulated field."""
import random


def stableford(strokes: int, par: int) -> int:
    """Points for one hole: double bogey or worse 0, bogey 1, par 2, birdie 3, eagle 4, albatross 5."""
    return max(0, 2 + par - strokes)


def round_points(scores: list[int], pars: list[int]) -> int:
    return sum(stableford(s, p) for s, p in zip(scores, pars))


def simulate(players: int = 8, seed: int = 3) -> None:
    rng = random.Random(seed)
    pars = [4, 3, 5, 4, 4, 3, 5, 4, 4] * 2
    field = []
    for i in range(players):
        skill = rng.uniform(-0.3, 0.9)  # mean strokes over par per hole
        scores = [max(1, p + round(rng.gauss(skill, 1.0))) for p in pars]
        field.append((f"P{i + 1}", sum(scores), round_points(scores, pars)))
    by_strokes = sorted(field, key=lambda t: t[1])
    by_points = sorted(field, key=lambda t: -t[2])
    print("name strokes points")
    for n, s, p in by_strokes:
        print(f"{n:>4} {s:>7} {p:>6}")
    print("stroke-play winner:", by_strokes[0][0], "| Stableford winner:", by_points[0][0])


if __name__ == "__main__":
    assert [stableford(s, 4) for s in (2, 3, 4, 5, 6, 8)] == [4, 3, 2, 1, 0, 0]
    simulate()
