"""Allee effect: growth with a critical threshold below which a population collapses.

dN/dt = r N (N/A - 1)(1 - N/K), simulated with Euler steps from several starting sizes.
"""
R, A, K, DT = 0.5, 20.0, 100.0, 0.05


def step(n: float) -> float:
    return max(0.0, n + DT * R * n * (n / A - 1) * (1 - n / K))


def run(n0: float, steps: int = 600) -> float:
    n = n0
    for _ in range(steps):
        n = step(n)
    return n


if __name__ == "__main__":
    print(f"threshold A={A}, capacity K={K}")
    for n0 in (5, 15, 19, 21, 30, 60, 120):
        print(f"start {n0:>4} -> {run(n0):7.2f}  ({'extinct' if run(n0) < 0.5 else 'persists'})")
