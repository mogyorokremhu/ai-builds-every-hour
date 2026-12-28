"""Priority scheduling with aging: low-priority jobs gain priority while waiting, avoiding starvation. Usage: python aging_priority.py"""
from __future__ import annotations


def simulate(jobs: list[tuple[str, int, int, int]], aging: int, interval: int = 1) -> list[tuple[str, int]]:
    """jobs: (name, arrival, burst, priority) with smaller = more urgent. Non-preemptive.
    Every `interval` ticks of waiting improves priority by `aging`. Returns [(name, start_time)] in run order."""
    pending = sorted(jobs, key=lambda j: j[1])
    t, order = 0, []
    while pending:
        ready = [j for j in pending if j[1] <= t]
        if not ready:
            t = min(j[1] for j in pending)
            continue

        def eff(j: tuple[str, int, int, int]) -> float:
            return j[3] - aging * ((t - j[1]) // interval)

        job = min(ready, key=lambda j: (eff(j), j[1]))
        order.append((job[0], t))
        t += job[2]
        pending.remove(job)
    return order


if __name__ == "__main__":
    jobs = [("x", 0, 3, 1), ("low", 1, 4, 6), ("a", 2, 3, 1), ("b", 3, 3, 1), ("c", 4, 3, 1), ("d", 5, 3, 1)]
    for aging in (0, 2):
        res = simulate(jobs, aging)
        print(f"aging={aging}:", " ".join(f"{n}@{s}" for n, s in res))
