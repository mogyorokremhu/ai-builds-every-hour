"""Flow vs density for the Nagel-Schreckenberg model (the 'fundamental diagram')."""
import random

from nasch import step


def flow(density: float, length: int = 200, vmax: int = 5, p: float = 0.3, ticks: int = 300, seed: int = 7) -> float:
    rng = random.Random(seed)
    n = max(1, int(length * density))
    cars = sorted(rng.sample(range(length), n))
    vel = [0] * n
    total = 0
    for t in range(ticks):
        cars, vel = step(cars, vel, length, vmax, p, rng)
        if t >= ticks // 3:
            total += sum(vel)
    return total / ((ticks - ticks // 3) * length)


if __name__ == "__main__":
    for k in range(1, 20):
        d = k / 20
        f = flow(d)
        print(f"density {d:.2f} flow {f:.3f} " + "#" * int(f * 100))
