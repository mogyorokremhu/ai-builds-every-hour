"""Simulated annealing for a random travelling-salesman instance."""
import math
import random


def tour_len(pts, order):
    return sum(math.dist(pts[order[i]], pts[order[(i + 1) % len(order)]]) for i in range(len(order)))


def anneal(pts, t0=10.0, cooling=0.9995, steps=40000, seed=1):
    rng = random.Random(seed)
    order = list(range(len(pts)))
    cur = tour_len(pts, order)
    best, best_order, t = cur, order[:], t0
    for _ in range(steps):
        i, j = sorted(rng.sample(range(len(pts)), 2))
        cand = order[:i] + order[i:j + 1][::-1] + order[j + 1:]  # 2-opt move
        c = tour_len(pts, cand)
        if c < cur or rng.random() < math.exp((cur - c) / t):
            order, cur = cand, c
            if cur < best:
                best, best_order = cur, order[:]
        t *= cooling
    return best_order, best


if __name__ == "__main__":
    rng = random.Random(7)
    pts = [(rng.random() * 100, rng.random() * 100) for _ in range(25)]
    print("initial length:", round(tour_len(pts, list(range(25))), 1))
    order, length = anneal(pts)
    print("annealed length:", round(length, 1))
    print("order:", order)
