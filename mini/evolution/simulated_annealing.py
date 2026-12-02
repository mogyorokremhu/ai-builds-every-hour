"""Simulated annealing on a bumpy 1-D function with a geometric cooling schedule."""
import math
import random

random.seed(5)


def f(x):
    return x * x / 10 + 3 * math.sin(3 * x) + 3


def anneal(t0=5.0, cooling=0.995, steps=4000):
    x = random.uniform(-10, 10)
    best = x
    t = t0
    for i in range(steps):
        y = x + random.gauss(0, 0.5)
        d = f(y) - f(x)
        if d < 0 or random.random() < math.exp(-d / t):
            x = y
            if f(x) < f(best):
                best = x
        t *= cooling
        if i % 1000 == 0:
            print(f"step {i:4d}  T={t:.4f}  x={x:+.3f}  f={f(x):.4f}")
    return best


if __name__ == "__main__":
    b = anneal()
    print(f"best x={b:.4f}  f={f(b):.4f}")
