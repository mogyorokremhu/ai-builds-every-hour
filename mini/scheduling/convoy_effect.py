"""Convoy effect: one long job ahead of short jobs inflates FCFS average waiting time.

Run: python convoy_effect.py
"""


def avg_wait(bursts: list[int]) -> float:
    t, total = 0, 0
    for b in bursts:
        total += t
        t += b
    return total / len(bursts)


def convoy_penalty(bursts: list[int]) -> float:
    """Average wait in given order minus the shortest-first (optimal) order."""
    return avg_wait(bursts) - avg_wait(sorted(bursts))


if __name__ == "__main__":
    jobs = [100, 2, 3, 1]
    print(avg_wait(jobs), avg_wait(sorted(jobs)), convoy_penalty(jobs))
    assert avg_wait(jobs) == (0 + 100 + 102 + 105) / 4
    assert convoy_penalty(sorted(jobs)) == 0
    assert convoy_penalty(jobs) > 70
    print("ok")
