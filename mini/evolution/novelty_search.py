"""Novelty search: reward behaviours that are different, not fitter, on a deceptive maze-like task."""
import random

random.seed(7)
N = 40  # genome length: a path of +1/-1 steps
TARGET = 24  # objective: end position near TARGET, but a trap region rewards a local peak at -10


def endpoint(g):
    return sum(g)


def objective(g):
    x = endpoint(g)
    return 30 - abs(x + 10) if x < 0 else 20 - abs(x - TARGET)  # deceptive: local peak at -10


def mutate(g, rate=0.08):
    return [-s if random.random() < rate else s for s in g]


def novelty(x, archive, k=5):
    d = sorted(abs(x - a) for a in archive)
    return sum(d[:k]) / min(k, len(d)) if d else 0.0


def run(use_novelty, gens=60, pop=40):
    P = [[random.choice((-1, 1)) for _ in range(N)] for _ in range(pop)]
    archive = []
    for _ in range(gens):
        eps = [endpoint(g) for g in P]
        score = [novelty(e, archive + eps[:i] + eps[i + 1:]) if use_novelty else objective(g)
                 for i, (g, e) in enumerate(zip(P, eps))]
        archive.extend(sorted(set(eps), key=lambda e: -score[eps.index(e)])[:2])
        ranked = [g for _, g in sorted(zip(score, P), key=lambda t: -t[0])]
        P = ranked[: pop // 2]
        P += [mutate(random.choice(ranked[: pop // 2])) for _ in range(pop - len(P))]
    return max(objective(g) for g in P), max(endpoint(g) for g in P)


if __name__ == "__main__":
    for name, flag in (("objective", False), ("novelty  ", True)):
        best, far = run(flag)
        print(f"{name}: best objective {best}, farthest endpoint {far}")
