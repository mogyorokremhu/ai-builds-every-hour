"""Earliest-deadline-first scheduling simulation of periodic tasks. Usage: python edf_scheduler.py"""
from __future__ import annotations


def simulate(tasks: list[tuple[int, int]], horizon: int) -> tuple[str, list[str]]:
    """tasks = [(C, T)] with implicit deadlines. Returns (timeline, missed-deadline messages)."""
    jobs: list[list[int]] = []  # [deadline, remaining, task]
    line, missed = [], []
    for t in range(horizon):
        for i, (c, p) in enumerate(tasks):
            if t % p == 0:
                jobs.append([t + p, c, i])
        for j in jobs:
            if j[1] > 0 and t >= j[0]:
                missed.append(f"task {j[2]} missed deadline {j[0]}")
                j[1] = 0
        ready = [j for j in jobs if j[1] > 0]
        if ready:
            j = min(ready, key=lambda x: x[0])
            j[1] -= 1
            line.append(chr(ord("A") + j[2]))
        else:
            line.append(".")
        jobs = [j for j in jobs if j[1] > 0]
    return "".join(line), missed


if __name__ == "__main__":
    for ts in ([(1, 4), (2, 6), (3, 8)], [(2, 4), (3, 6)], [(3, 5), (4, 7)]):
        tl, miss = simulate(ts, 24)
        print(ts, f"U={sum(c/t for c,t in ts):.2f}")
        print(" ", tl, miss or "ok")
