"""Shortest-job-first (non-preemptive) and shortest-remaining-time-first (preemptive).

Run: python sjf.py
"""


def sjf(procs: list[tuple[str, int, int]]) -> dict[str, int]:
    """Non-preemptive SJF. procs = (name, arrival, burst). Returns finish times."""
    todo = sorted(procs, key=lambda p: p[1])
    t, finish = 0, {}
    while todo:
        ready = [p for p in todo if p[1] <= t]
        if not ready:
            t = min(p[1] for p in todo)
            continue
        p = min(ready, key=lambda p: (p[2], p[1]))
        todo.remove(p)
        t += p[2]
        finish[p[0]] = t
    return finish


def srtf(procs: list[tuple[str, int, int]]) -> dict[str, int]:
    """Preemptive SJF, simulated one tick at a time."""
    rem = {n: b for n, _, b in procs}
    arr = {n: a for n, a, _ in procs}
    t, finish = 0, {}
    while rem:
        ready = [n for n in rem if arr[n] <= t]
        if not ready:
            t += 1
            continue
        n = min(ready, key=lambda n: (rem[n], arr[n]))
        rem[n] -= 1
        t += 1
        if rem[n] == 0:
            del rem[n]
            finish[n] = t
    return finish


if __name__ == "__main__":
    jobs = [("A", 0, 7), ("B", 2, 4), ("C", 4, 1), ("D", 5, 4)]
    a, b = sjf(jobs), srtf(jobs)
    print("SJF :", a)
    print("SRTF:", b)
    assert a == {"A": 7, "C": 8, "B": 12, "D": 16}
    assert b == {"C": 5, "B": 7, "D": 11, "A": 16}
    print("ok")
