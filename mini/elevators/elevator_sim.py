"""Single-elevator simulation: passengers arrive randomly; reports mean wait."""
import random
from dataclasses import dataclass


@dataclass
class Passenger:
    t: int
    src: int
    dst: int
    picked: int = -1
    done: int = -1


def simulate(floors: int = 10, ticks: int = 600, rate: float = 0.15, seed: int = 1):
    rng = random.Random(seed)
    waiting: list[Passenger] = []
    riding: list[Passenger] = []
    finished: list[Passenger] = []
    pos, direction = 0, 1
    for t in range(ticks):
        if rng.random() < rate:
            a, b = rng.sample(range(floors), 2)
            waiting.append(Passenger(t, a, b))
        for p in [p for p in riding if p.dst == pos]:
            p.done = t
            riding.remove(p)
            finished.append(p)
        for p in [p for p in waiting if p.src == pos]:
            p.picked = t
            waiting.remove(p)
            riding.append(p)
        targets = [p.dst for p in riding] + [p.src for p in waiting]
        if not targets:
            continue
        if direction == 1 and not any(x > pos for x in targets):
            direction = -1
        elif direction == -1 and not any(x < pos for x in targets):
            direction = 1
        pos += direction
        pos = max(0, min(floors - 1, pos))
    return finished


if __name__ == "__main__":
    done = simulate()
    waits = [p.picked - p.t for p in done]
    trips = [p.done - p.picked for p in done]
    print(f"served {len(done)} passengers")
    print(f"mean wait {sum(waits)/len(waits):.1f} ticks, mean ride {sum(trips)/len(trips):.1f} ticks")
