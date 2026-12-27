"""Fitness-proportional (roulette) selection vs rank selection: how often the best of a skewed population is picked."""
import random

random.seed(5)


def roulette(fits):
    r = random.uniform(0, sum(fits))
    acc = 0.0
    for i, f in enumerate(fits):
        acc += f
        if r <= acc:
            return i
    return len(fits) - 1


def rank(fits):
    order = sorted(range(len(fits)), key=lambda i: fits[i])
    weights = [0] * len(fits)
    for r, i in enumerate(order, 1):
        weights[i] = r
    return random.choices(range(len(fits)), weights)[0]


if __name__ == "__main__":
    fits = [1000.0] + [1.0] * 19  # one super-individual dominates raw fitness
    trials = 20000
    for name, fn in (("roulette", roulette), ("rank", rank)):
        best = sum(fn(fits) == 0 for _ in range(trials)) / trials
        print(f"{name:9s} picks the best {best:6.1%} of the time")
