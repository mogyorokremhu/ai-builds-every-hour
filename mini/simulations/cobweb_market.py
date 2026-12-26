"""Cobweb model: price oscillation with lagged supply. Usage: python cobweb_market.py [supply_slope]
Demand q = a - b*p; supply q = c + d*p_prev. Stable when d/b < 1, explosive when d/b > 1."""
import sys


def run(a: float, b: float, c: float, d: float, p0: float, steps: int) -> list[float]:
    prices = [p0]
    for _ in range(steps):
        q = c + d * prices[-1]
        prices.append((a - q) / b)
    return prices


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8
    a, b, c = 20.0, 1.0, 2.0
    eq = (a - c) / (b + d)
    prices = run(a, b, c, d, eq + 2.0, 12)
    print(f"d/b = {d / b:.2f}  equilibrium price = {eq:.2f}")
    for t, p in enumerate(prices):
        bar = "#" * max(0, min(60, int(p * 2)))
        print(f"t={t:>2} {p:8.2f} {bar}")
