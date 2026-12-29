"""Dollar-cost averaging vs lump sum on a price series. Run: python dollar_cost_avg.py."""


def dca(prices: list[float], per_period: float) -> tuple[float, float]:
    """Return (shares, average cost per share) buying a fixed amount each period."""
    shares = sum(per_period / p for p in prices)
    return shares, per_period * len(prices) / shares


def lump(prices: list[float], total: float) -> float:
    """Shares bought by investing everything at the first price."""
    return total / prices[0]


if __name__ == "__main__":
    series = [10, 8, 6, 8, 10, 12, 11, 9]
    sh, avg = dca(series, 100)
    print(f"DCA: {sh:.2f} shares, avg cost {avg:.2f}, final value {sh * series[-1]:.2f}")
    ls = lump(series, 800)
    print(f"Lump sum: {ls:.2f} shares, final value {ls * series[-1]:.2f}")
