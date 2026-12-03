"""Multi-level feedback queue: jobs drop a level after using a full quantum.

jobs = (name, burst), all arrive at t=0. Run: python mlfq.py
"""
from collections import deque


def mlfq(jobs: list[tuple[str, int]], quanta: tuple[int, ...] = (1, 2, 4)) -> list[tuple[str, int]]:
    """Return a timeline of (name, level) slices, one per tick."""
    queues = [deque() for _ in quanta]
    rem = dict(jobs)
    for n, _ in jobs:
        queues[0].append(n)
    out: list[tuple[str, int]] = []
    while any(queues):
        lvl = next(i for i, q in enumerate(queues) if q)
        n = queues[lvl].popleft()
        run = min(quanta[lvl], rem[n])
        out.extend([(n, lvl)] * run)
        rem[n] -= run
        if rem[n] > 0:
            queues[min(lvl + 1, len(quanta) - 1)].append(n)
    return out


if __name__ == "__main__":
    tl = mlfq([("A", 7), ("B", 2)])
    print("".join(n for n, _ in tl))
    assert len(tl) == 9
    assert tl[0] == ("A", 0) and tl[1] == ("B", 0)
    assert tl[-1] == ("A", 2)
    print("ok")
