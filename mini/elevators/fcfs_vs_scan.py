"""Compare first-come-first-served and SCAN (elevator algorithm) head travel."""
import random


def fcfs(start: int, reqs: list[int]) -> int:
    """Total floors travelled serving requests in arrival order."""
    pos, total = start, 0
    for r in reqs:
        total += abs(r - pos)
        pos = r
    return total


def scan(start: int, reqs: list[int], top: int = 20) -> int:
    """Go up serving everything above, then sweep down to the lowest request."""
    up = sorted(r for r in reqs if r >= start)
    down = sorted((r for r in reqs if r < start), reverse=True)
    total, pos = 0, start
    for r in up + down:
        total += abs(r - pos)
        pos = r
    return total


if __name__ == "__main__":
    random.seed(7)
    for trial in range(5):
        reqs = [random.randint(0, 20) for _ in range(12)]
        print(f"requests {reqs}\n  FCFS={fcfs(10, reqs):3d}  SCAN={scan(10, reqs):3d}")
