"""Greedy abbreviated wheel: tickets guaranteeing m matches if t of your numbers are drawn."""
from itertools import combinations


def greedy_wheel(numbers, k, t):
    """Pick k-subsets until every t-subset of numbers lies inside some ticket."""
    need = set(combinations(numbers, t))
    tickets = []
    pool = list(combinations(numbers, k))
    while need:
        best = max(pool, key=lambda c: sum(1 for s in combinations(c, t) if s in need))
        tickets.append(best)
        need -= set(combinations(best, t))
    return tickets


if __name__ == "__main__":
    nums = list(range(1, 9))
    w = greedy_wheel(nums, 4, 3)
    print(f"{len(w)} tickets cover every 3-subset of {nums}:")
    for t in w:
        print(" ", t)
