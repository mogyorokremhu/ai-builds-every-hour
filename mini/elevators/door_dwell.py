"""Door dwell time: how holding doors longer trades per-stop delay against missed passengers."""
import random


def run(dwell: int, stops: int = 2000, seed: int = 7) -> tuple[float, float]:
    """Return (mean delay per stop, fraction of stops where a latecomer made it in)."""
    rng = random.Random(seed)
    total, caught = 0, 0
    for _ in range(stops):
        late_gap = rng.randint(1, 8)  # ticks after doors open that a runner arrives
        total += dwell
        if late_gap <= dwell:
            caught += 1
            total += 1  # extra tick to let them board
    return total / stops, caught / stops


if __name__ == "__main__":
    for d in range(1, 9):
        delay, caught = run(d)
        print(f"dwell {d}: delay {delay:4.2f} ticks/stop, latecomers caught {caught:5.1%}")
