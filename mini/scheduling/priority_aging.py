"""Priority scheduling with aging so low-priority jobs cannot starve.

Lower number = higher priority. Every tick a waiting job's priority improves
by `age_rate` per tick waited. Run: python priority_aging.py
"""


def schedule(jobs: list[tuple[str, int, int]], age_rate: float = 0.0) -> list[str]:
    """jobs = (name, priority, burst), all arriving at t=0. Returns run order
    (one entry per tick), preemptive."""
    rem = {n: b for n, _, b in jobs}
    prio = {n: float(p) for n, p, _ in jobs}
    order: list[str] = []
    while rem:
        n = min(rem, key=lambda k: (prio[k], k))
        order.append(n)
        rem[n] -= 1
        if rem[n] == 0:
            del rem[n]
        for k in rem:
            if k != n:
                prio[k] -= age_rate
    return order


if __name__ == "__main__":
    jobs = [("hi", 1, 6), ("lo", 9, 2)]
    plain = schedule(jobs)
    aged = schedule(jobs, age_rate=2.0)
    print("no aging:", "".join(x[0] for x in plain))
    print("aging   :", "".join(x[0] for x in aged))
    assert plain == ["hi"] * 6 + ["lo"] * 2
    assert aged.index("lo") < 6  # lo gets CPU before hi finishes
    print("ok")
