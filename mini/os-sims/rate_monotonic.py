"""Rate-monotonic scheduling: utilization bound test and exact response-time analysis. Usage: python rate_monotonic.py"""
from __future__ import annotations
import math


def liu_layland_bound(n: int) -> float:
    """Sufficient utilization bound n(2^(1/n) - 1)."""
    return n * (2 ** (1 / n) - 1)


def response_times(tasks: list[tuple[int, int]]) -> list[int | None]:
    """tasks = [(C, T)], deadline = period. Returns worst-case response time per task
    (sorted by period, shortest first), or None if it misses its deadline."""
    ts = sorted(tasks, key=lambda t: t[1])
    out: list[int | None] = []
    for i, (c, t) in enumerate(ts):
        r = c
        while True:
            nxt = c + sum(math.ceil(r / tj) * cj for cj, tj in ts[:i])
            if nxt > t:
                out.append(None)
                break
            if nxt == r:
                out.append(r)
                break
            r = nxt
    return out


if __name__ == "__main__":
    for name, ts in [("easy", [(1, 4), (2, 6), (1, 12)]), ("tight", [(2, 5), (4, 7)]), ("over", [(3, 5), (3, 7)])]:
        u = sum(c / t for c, t in ts)
        print(f"{name}: U={u:.3f} bound={liu_layland_bound(len(ts)):.3f} R={response_times(ts)}")
