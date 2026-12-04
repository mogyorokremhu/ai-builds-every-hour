"""How many elevators does a building need? Sweep 1-4 cars sharing the load."""
import random


def mean_wait(cars: int, floors: int = 12, ticks: int = 800, rate: float = 0.3, seed: int = 3) -> float:
    rng = random.Random(seed)
    pos = [0] * cars
    busy = [0] * cars
    waits = []
    for t in range(ticks):
        busy = [max(0, b - 1) for b in busy]
        if rng.random() < rate:
            src, dst = rng.sample(range(floors), 2)
            free = [i for i in range(cars) if busy[i] == 0]
            pool = free or list(range(cars))
            i = min(pool, key=lambda k: abs(pos[k] - src) + busy[k])
            wait = abs(pos[i] - src) + busy[i]
            waits.append(wait)
            busy[i] += abs(pos[i] - src) + abs(src - dst)
            pos[i] = dst
    return sum(waits) / len(waits)


if __name__ == "__main__":
    for c in range(1, 5):
        print(f"{c} car(s): mean wait {mean_wait(c):6.1f} ticks")
