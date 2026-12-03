"""Earliest-deadline-first real-time scheduling (preemptive, unit ticks).

tasks = (name, period, wcet); deadline = period. Run: python edf.py
"""
from math import lcm


def utilization(tasks: list[tuple[str, int, int]]) -> float:
    return sum(c / p for _, p, c in tasks)


def simulate(tasks: list[tuple[str, int, int]]) -> tuple[str, bool]:
    """Simulate one hyperperiod. Returns (timeline string, all deadlines met)."""
    hyper = lcm(*(p for _, p, _ in tasks))
    jobs: list[list] = []  # [deadline, name, remaining]
    line = []
    ok = True
    for t in range(hyper):
        for n, p, c in tasks:
            if t % p == 0:
                jobs.append([t + p, n, c])
        if any(j[0] <= t for j in jobs):
            ok = False
        if jobs:
            jobs.sort(key=lambda j: (j[0], j[1]))
            jobs[0][2] -= 1
            line.append(jobs[0][1][0])
            if jobs[0][2] == 0:
                jobs.pop(0)
        else:
            line.append(".")
    if jobs:
        ok = False
    return "".join(line), ok


if __name__ == "__main__":
    tasks = [("a", 4, 1), ("b", 5, 2), ("c", 10, 3)]
    print(f"U = {utilization(tasks):.2f}")
    tl, ok = simulate(tasks)
    print(tl, "deadlines met" if ok else "MISSED")
    assert ok and utilization(tasks) <= 1
    _, bad = simulate([("x", 2, 2), ("y", 3, 1)])
    assert not bad
    print("ok")
