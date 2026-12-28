"""Compare a mite wash count against treatment thresholds."""
import sys


def mites_per_100(mites: int, bees: int) -> float:
    return 100 * mites / max(1, bees)


def verdict(rate: float, honey_flow: bool) -> str:
    limit = 3.0 if honey_flow else 2.0
    if rate >= limit * 2:
        return "treat immediately"
    if rate >= limit:
        return "treat soon"
    return "monitor again in 2-4 weeks"


if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    b = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    r = mites_per_100(m, b)
    print(f"{r:.1f} mites/100 bees: {verdict(r, honey_flow=False)}")
