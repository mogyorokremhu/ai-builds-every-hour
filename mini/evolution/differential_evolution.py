"""Differential evolution (DE/rand/1/bin) minimising the Rastrigin function."""
import math
import random

random.seed(3)


def rastrigin(x):
    return 10 * len(x) + sum(v * v - 10 * math.cos(2 * math.pi * v) for v in x)


def de(dim=3, np_=30, f=0.7, cr=0.9, gens=300):
    pop = [[random.uniform(-5.12, 5.12) for _ in range(dim)] for _ in range(np_)]
    fit = [rastrigin(p) for p in pop]
    for g in range(gens):
        for i in range(np_):
            a, b, c = random.sample([p for j, p in enumerate(pop) if j != i], 3)
            jr = random.randrange(dim)
            trial = [a[k] + f * (b[k] - c[k]) if (random.random() < cr or k == jr) else pop[i][k] for k in range(dim)]
            ft = rastrigin(trial)
            if ft <= fit[i]:
                pop[i], fit[i] = trial, ft
        if g % 100 == 0:
            print(f"gen {g:3d}  best={min(fit):.6f}")
    k = fit.index(min(fit))
    return pop[k], fit[k]


if __name__ == "__main__":
    x, v = de()
    print("best x:", [round(t, 4) for t in x], "f =", round(v, 8))
