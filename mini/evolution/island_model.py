"""Island-model genetic algorithm: sub-populations evolve separately and swap migrants on a ring."""
import random

random.seed(3)
L = 60


def fitness(g):
    """Deceptive trap blocks of 4 bits: all-ones scores 8, otherwise fewer ones is better."""
    total = 0
    for i in range(0, L, 4):
        u = sum(g[i:i + 4])
        total += 8 if u == 4 else 3 - u
    return total


def evolve(pop, mut=0.02):
    pop.sort(key=fitness, reverse=True)
    elite = pop[: len(pop) // 2]
    kids = []
    while len(elite) + len(kids) < len(pop):
        a, b = random.sample(elite, 2)
        cut = random.randrange(1, L)
        kid = a[:cut] + b[cut:]
        kids.append([1 - x if random.random() < mut else x for x in kid])
    return elite + kids


def run(islands=4, size=30, gens=80, every=10):
    isl = [[[random.randint(0, 1) for _ in range(L)] for _ in range(size)] for _ in range(islands)]
    for gen in range(1, gens + 1):
        isl = [evolve(p) for p in isl]
        if gen % every == 0:
            best = [max(p, key=fitness) for p in isl]
            for i, p in enumerate(isl):
                p[-1] = list(best[(i - 1) % islands])
    return max(fitness(g) for p in isl for g in p)


if __name__ == "__main__":
    print("max possible:", 8 * (L // 4))
    print("single pop :", run(islands=1, size=120))
    print("4 islands  :", run(islands=4, size=30))
