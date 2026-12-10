"""Logistic growth with harvesting: find maximum sustainable yield numerically."""


def simulate(r=0.4, K=1000.0, harvest_rate=0.0, n0=100.0, years=200):
    n = n0
    for _ in range(years):
        n = max(0.0, n + r * n * (1 - n / K) - harvest_rate * n)
    return n


def yield_at(harvest_rate, **kw):
    return harvest_rate * simulate(harvest_rate=harvest_rate, **kw)


if __name__ == "__main__":
    r, K = 0.4, 1000.0
    best = max((h / 100 for h in range(0, 60)), key=lambda h: yield_at(h, r=r, K=K))
    print(f"best harvest rate ~ {best:.2f} (theory r/2 = {r / 2:.2f}); "
          f"yield {yield_at(best, r=r, K=K):.1f} (theory rK/4 = {r * K / 4:.1f})")
    for h in (0.1, 0.2, 0.3, 0.4, 0.5):
        print(f"h={h:.1f} equilibrium {simulate(r=r, K=K, harvest_rate=h):7.1f}")
