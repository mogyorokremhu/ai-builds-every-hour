"""Gambler's ruin with a die: bet on high rolls, exact ruin probability vs. simulation."""
import random
import sys


def ruin_probability(start: int, goal: int, p: float) -> float:
    """Exact probability of hitting 0 before goal, win prob p per unit bet."""
    if p == 0.5:
        return 1 - start / goal
    r = (1 - p) / p
    return (r**start - r**goal) / (1 - r**goal)


def simulate(start: int, goal: int, p: float, trials: int = 20000) -> float:
    ruined = 0
    for _ in range(trials):
        money = start
        while 0 < money < goal:
            money += 1 if random.random() < p else -1
        ruined += money == 0
    return ruined / trials


def main() -> None:
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    goal = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    p = 3 / 6 - 1 / 36  # bet on d6 >= 4 with a small house edge
    print(f"p(win)={p:.4f} start={start} goal={goal}")
    print(f"exact ruin  : {ruin_probability(start, goal, p):.4f}")
    print(f"simulated   : {simulate(start, goal, p):.4f}")


if __name__ == "__main__":
    main()
