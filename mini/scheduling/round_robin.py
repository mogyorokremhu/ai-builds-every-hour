"""Round-robin CPU scheduling with a time quantum.

Run: python round_robin.py
"""
from collections import deque


def round_robin(procs: list[tuple[str, int, int]], quantum: int):
    """procs = (name, arrival, burst). Returns (timeline, finish_times)."""
    procs = sorted(procs, key=lambda p: p[1])
    remaining = {n: b for n, _, b in procs}
    queue: deque[str] = deque()
    timeline: list[tuple[str, int, int]] = []
    finish: dict[str, int] = {}
    t, i = 0, 0
    while i < len(procs) or queue:
        while i < len(procs) and procs[i][1] <= t:
            queue.append(procs[i][0]); i += 1
        if not queue:
            t = procs[i][1]
            continue
        name = queue.popleft()
        run = min(quantum, remaining[name])
        timeline.append((name, t, t + run))
        t += run
        remaining[name] -= run
        while i < len(procs) and procs[i][1] <= t:
            queue.append(procs[i][0]); i += 1
        if remaining[name]:
            queue.append(name)
        else:
            finish[name] = t
    return timeline, finish


if __name__ == "__main__":
    tl, fin = round_robin([("A", 0, 5), ("B", 1, 3), ("C", 2, 1)], 2)
    print(" ".join(f"{n}[{s}-{e}]" for n, s, e in tl))
    assert fin == {"C": 5, "B": 8, "A": 9}, fin
    assert sum(e - s for _, s, e in tl) == 9
    print("finish:", fin, "- ok")
