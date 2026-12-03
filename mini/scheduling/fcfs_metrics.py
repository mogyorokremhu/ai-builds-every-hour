"""First-come-first-served scheduling with waiting/turnaround metrics.

jobs = (name, arrival, burst). Run: python fcfs_metrics.py
"""


def fcfs(jobs: list[tuple[str, int, int]]) -> dict[str, tuple[int, int, int]]:
    """Return {name: (finish, turnaround, waiting)}."""
    t = 0
    out: dict[str, tuple[int, int, int]] = {}
    for name, arr, burst in sorted(jobs, key=lambda j: (j[1], j[0])):
        t = max(t, arr) + burst
        out[name] = (t, t - arr, t - arr - burst)
    return out


if __name__ == "__main__":
    res = fcfs([("A", 0, 5), ("B", 1, 3), ("C", 2, 1)])
    for n, (f, ta, w) in res.items():
        print(f"{n}: finish={f} turnaround={ta} waiting={w}")
    assert res["A"] == (5, 5, 0) and res["B"] == (8, 7, 4) and res["C"] == (9, 7, 6)
    print("avg waiting:", sum(w for *_, w in res.values()) / len(res))
    print("ok")
