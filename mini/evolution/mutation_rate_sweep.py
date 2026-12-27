"""Sweep the per-bit mutation rate of a (1+1) EA on OneMax and report mean evaluations to reach the optimum."""
import random

random.seed(21)


def run(n, rate, cap=20000):
    x = [random.random() < 0.5 for _ in range(n)]
    score = sum(x)
    for evals in range(1, cap + 1):
        y = [b ^ (random.random() < rate) for b in x]
        s = sum(y)
        if s >= score:
            x, score = y, s
        if score == n:
            return evals
    return cap


if __name__ == "__main__":
    n = 40
    print(f"OneMax n={n}: mean evaluations over 30 runs (cap 20000)")
    for mult in (0.1, 0.5, 1, 2, 4, 8):
        rate = mult / n
        mean = sum(run(n, rate) for _ in range(30)) / 30
        print(f"  rate = {mult:>3}/n  ->  {mean:8.1f}")
