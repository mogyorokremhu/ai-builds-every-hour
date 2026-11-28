"""Monte Carlo retirement withdrawal simulation. Usage: python retirement_sim.py [nest_egg] [withdraw] [years] [trials]"""
import random
import sys


def survives(egg: float, withdraw: float, years: int, mean: float, sd: float, inflation: float, rng: random.Random) -> bool:
    """True if the portfolio lasts `years` with inflation-adjusted withdrawals."""
    w = withdraw
    for _ in range(years):
        egg -= w
        if egg <= 0:
            return False
        egg *= 1 + rng.gauss(mean, sd)
        w *= 1 + inflation
    return True


def success_rate(egg: float, withdraw: float, years: int, trials: int = 2000, seed: int = 1) -> float:
    """Fraction of random market paths where the money doesn't run out."""
    rng = random.Random(seed)
    ok = sum(survives(egg, withdraw, years, 0.06, 0.12, 0.025, rng) for _ in range(trials))
    return ok / trials


def main(argv: list[str]) -> None:
    egg = float(argv[1]) if len(argv) > 1 else 1_000_000
    withdraw = float(argv[2]) if len(argv) > 2 else 40_000
    years = int(argv[3]) if len(argv) > 3 else 30
    trials = int(argv[4]) if len(argv) > 4 else 2000
    print(f"Nest egg {egg:,.0f}, {years} years, {trials} trials")
    for w in (withdraw * 0.75, withdraw, withdraw * 1.25, withdraw * 1.5):
        rate = success_rate(egg, w, years, trials)
        print(f"  withdraw {w:>9,.0f} ({w / egg * 100:4.1f}%): {rate * 100:5.1f}% {'#' * int(rate * 30)}")


if __name__ == "__main__":
    main(sys.argv)
