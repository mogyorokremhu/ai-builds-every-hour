"""(1+1) evolution strategy with the 1/5th success rule, minimising the sphere function."""
import random

random.seed(5)


def sphere(x):
    return sum(v * v for v in x)


def run(dim=10, gens=600, sigma=1.0):
    x = [random.uniform(-5, 5) for _ in range(dim)]
    fx = sphere(x)
    successes = 0
    for g in range(1, gens + 1):
        y = [v + random.gauss(0, sigma) for v in x]
        fy = sphere(y)
        if fy < fx:
            x, fx = y, fy
            successes += 1
        if g % 20 == 0:
            rate = successes / 20
            sigma *= 0.82 if rate < 0.2 else (1 / 0.82 if rate > 0.2 else 1)
            successes = 0
        if g % 100 == 0:
            print(f"gen {g:4d}  f={fx:.3e}  sigma={sigma:.3e}")
    return fx


if __name__ == "__main__":
    run()
