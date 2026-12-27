"""Round-robin vs FIFO scheduling of jobs with a heavy-tailed size mix: mean response time."""
import random
from collections import deque


def jobs(n: int, seed: int = 3) -> list[tuple[float, float]]:
    rng = random.Random(seed)
    t, out = 0.0, []
    for _ in range(n):
        t += rng.expovariate(0.8)
        size = rng.expovariate(1 / 0.2) if rng.random() < 0.9 else rng.expovariate(1 / 6.0)
        out.append((t, size))
    return out


def fifo(js) -> float:
    free, total = 0.0, 0.0
    for a, s in js:
        free = max(free, a) + s
        total += free - a
    return total / len(js)


def round_robin(js, quantum: float = 0.1) -> float:
    q: deque[list[float]] = deque()
    t, i, total = 0.0, 0, 0.0
    while i < len(js) or q:
        if not q:
            t = max(t, js[i][0])
        while i < len(js) and js[i][0] <= t:
            q.append([js[i][0], js[i][1]])
            i += 1
        a, rem = q.popleft()
        run = min(quantum, rem)
        t += run
        while i < len(js) and js[i][0] <= t:
            q.append([js[i][0], js[i][1]])
            i += 1
        if rem - run > 1e-12:
            q.append([a, rem - run])
        else:
            total += t - a
    return total / len(js)


if __name__ == "__main__":
    js = jobs(4000)
    f, r = fifo(js), round_robin(js)
    print(f"FIFO mean response {f:7.2f}\nRound-robin       {r:7.2f}")
    assert r < f
    print("ok: sharing the server rescues short jobs stuck behind long ones")
