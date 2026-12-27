"""Second-price (Vickrey) auction: truthful bidding is weakly dominant, checked by brute force."""
import itertools


def outcome(bids: list[float]) -> tuple[int, float]:
    """Winner index (ties -> lowest index) and the price paid (second-highest bid)."""
    w = max(range(len(bids)), key=lambda i: (bids[i], -i))
    price = max(b for i, b in enumerate(bids) if i != w)
    return w, price


def utility(value: float, bids: list[float], me: int = 0) -> float:
    w, price = outcome(bids)
    return value - price if w == me else 0.0


if __name__ == "__main__":
    grid = [x / 2 for x in range(0, 11)]
    value = 3.0
    violations = 0
    for others in itertools.product(grid, repeat=2):
        truth = utility(value, [value, *others])
        for dev in grid:
            if utility(value, [dev, *others]) > truth + 1e-12:
                violations += 1
    print(f"profitable deviations from truthful bid {value}: {violations}")
