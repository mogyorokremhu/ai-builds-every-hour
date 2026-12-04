"""Expected seedling count from germination rate, with a sowing-density suggestion."""
import math


def expected_seedlings(seeds: int, rate: float) -> float:
    """Expected number of seedlings for ``seeds`` sown at germination ``rate`` (0-1)."""
    return seeds * rate


def seeds_needed(target: int, rate: float, confidence: float = 0.9) -> int:
    """Smallest sowing count giving at least ``target`` seedlings with given confidence."""
    n = target
    while True:
        # P(X >= target) for X ~ Binomial(n, rate)
        p = sum(math.comb(n, k) * rate**k * (1 - rate) ** (n - k) for k in range(target, n + 1))
        if p >= confidence:
            return n
        n += 1


def main() -> None:
    for rate in (0.95, 0.8, 0.6, 0.4):
        print(f"rate {rate:.0%}: sow {seeds_needed(10, rate)} seeds for 10 plants (90% sure)")


if __name__ == "__main__":
    main()
