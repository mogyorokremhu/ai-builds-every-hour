"""Track a schema (building block) through a GA on OneMax: observed vs. predicted growth from the schema theorem."""
import random

random.seed(8)
N, L, POP = 30, 12, 120
SCHEMA = range(0, 4)  # defining positions: first four bits must be 1


def fitness(ind):
    return sum(ind)


def has_schema(ind):
    return all(ind[i] for i in SCHEMA)


def step(pop):
    fits = [fitness(i) + 1 for i in pop]
    new = []
    while len(new) < POP:
        a, b = random.choices(pop, fits, k=2)
        c = random.randrange(1, L)
        child = a[:c] + b[c:]
        child = [g ^ (random.random() < 0.005) for g in child]
        new.append(child)
    return new


if __name__ == "__main__":
    pop = [[random.random() < 0.5 for _ in range(L)] for _ in range(POP)]
    for gen in range(9):
        members = [i for i in pop if has_schema(i)]
        mean_all = sum(map(fitness, pop)) / POP
        mean_s = sum(map(fitness, members)) / len(members) if members else 0
        pred = len(members) * mean_s / mean_all if members else 0
        print(f"gen {gen}: schema count {len(members):3d}  fitness ratio {mean_s / mean_all if members else 0:4.2f}  predicted next ~{pred:5.1f}")
        pop = step(pop)
