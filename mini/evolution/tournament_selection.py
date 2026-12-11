"""Selection pressure: how tournament size changes the average fitness gain per generation."""
import random

random.seed(3)


def tournament(pop, fit, k):
    return max(random.sample(range(len(pop)), k), key=lambda i: fit[i])


def experiment(k, n=200, gens=15):
    pop = [random.random() for _ in range(n)]  # fitness == value
    for _ in range(gens):
        pop = [min(1.0, max(0.0, pop[tournament(pop, pop, k)] + random.gauss(0, 0.01)))
               for _ in range(n)]
    return sum(pop) / n


if __name__ == "__main__":
    for k in (1, 2, 3, 5, 8):
        print(f"tournament size {k}: mean fitness after 15 gens = {experiment(k):.3f}")
