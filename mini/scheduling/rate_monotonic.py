"""Rate-monotonic scheduling: Liu-Layland bound and exact response-time analysis.

tasks = (name, period, wcet); deadline = period. Run: python rate_monotonic.py
"""
from math import ceil


def ll_bound(n: int) -> float:
    return n * (2 ** (1 / n) - 1)


def response_times(tasks: list[tuple[str, int, int]]) -> dict[str, int | None]:
    """Exact worst-case response time per task (None if it exceeds its period)."""
    order = sorted(tasks, key=lambda t: t[1])
    out: dict[str, int | None] = {}
    for i, (name, period, c) in enumerate(order):
        r = c
        while True:
            nxt = c + sum(ceil(r / p) * cc for _, p, cc in order[:i])
            if nxt > period:
                out[name] = None
                break
            if nxt == r:
                out[name] = r
                break
            r = nxt
    return out


if __name__ == "__main__":
    ts = [("a", 4, 1), ("b", 5, 2), ("c", 10, 1)]
    u = sum(c / p for _, p, c in ts)
    print(f"U={u:.3f} bound={ll_bound(3):.3f}")
    rt = response_times(ts)
    print(rt)
    assert all(v is not None for v in rt.values()) and rt["a"] == 1
    assert response_times([("x", 2, 1), ("y", 3, 2)])["y"] is None
    print("ok")
