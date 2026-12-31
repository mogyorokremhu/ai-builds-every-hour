"""Detailed balance: compute the stationary distribution and test whether a chain is reversible."""


def stationary(P: list[list[float]], iters: int = 5000) -> list[float]:
    n = len(P)
    pi = [1 / n] * n
    for _ in range(iters):
        pi = [sum(pi[i] * P[i][j] for i in range(n)) for j in range(n)]
    return pi


def is_reversible(P: list[list[float]], tol: float = 1e-8) -> bool:
    pi = stationary(P)
    n = len(P)
    return all(abs(pi[i] * P[i][j] - pi[j] * P[j][i]) < tol for i in range(n) for j in range(n))


if __name__ == "__main__":
    birth_death = [[0.5, 0.5, 0], [0.25, 0.5, 0.25], [0, 0.5, 0.5]]
    cycle = [[0.1, 0.8, 0.1], [0.1, 0.1, 0.8], [0.8, 0.1, 0.1]]
    print("birth-death reversible:", is_reversible(birth_death))
    print("biased cycle reversible:", is_reversible(cycle))
