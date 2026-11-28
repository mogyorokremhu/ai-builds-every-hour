"""A tiny (mu, lambda) evolution strategy with self-adapting step size minimising the Rosenbrock function."""
import random

random.seed(11)


def rosenbrock(x):
    return sum(100 * (x[i + 1] - x[i] ** 2) ** 2 + (1 - x[i]) ** 2 for i in range(len(x) - 1))


def es(dim=4, mu=5, lam=30, gens=800):
    pop = [([random.uniform(-2, 2) for _ in range(dim)], 0.5) for _ in range(mu)]
    for g in range(gens):
        kids = []
        for _ in range(lam):
            x, s = random.choice(pop)
            s2 = s * 2.718 ** (random.gauss(0, 1) / dim ** 0.5 * 0.5)
            kids.append(([xi + s2 * random.gauss(0, 1) for xi in x], s2))
        pop = sorted(kids, key=lambda k: rosenbrock(k[0]))[:mu]
        if g % 200 == 0:
            print(f"gen {g:4d}  f={rosenbrock(pop[0][0]):.6f}  sigma={pop[0][1]:.4f}")
    return pop[0]


if __name__ == "__main__":
    x, s = es()
    print("best x:", [round(v, 3) for v in x], "f =", round(rosenbrock(x), 8))
