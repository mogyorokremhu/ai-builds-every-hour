"""Nagel-Schreckenberg traffic model on a ring road; prints a space-time diagram."""
import random
import sys


def step(cars: list[int], vel: list[int], length: int, vmax: int, p: float, rng: random.Random):
    """Advance one tick. cars are sorted positions on a ring of `length` cells."""
    n = len(cars)
    new_vel = []
    for i in range(n):
        gap = (cars[(i + 1) % n] - cars[i] - 1) % length if n > 1 else length
        v = min(vel[i] + 1, vmax, gap)
        if v > 0 and rng.random() < p:
            v -= 1
        new_vel.append(v)
    new_cars = [(c + v) % length for c, v in zip(cars, new_vel)]
    order = sorted(range(n), key=lambda i: new_cars[i])
    return [new_cars[i] for i in order], [new_vel[i] for i in order]


def main(length=70, density=0.25, steps=25, vmax=5, p=0.3, seed=1):
    rng = random.Random(seed)
    cars = sorted(rng.sample(range(length), int(length * density)))
    vel = [0] * len(cars)
    for _ in range(steps):
        row = ["."] * length
        for c, v in zip(cars, vel):
            row[c] = str(v)
        print("".join(row))
        cars, vel = step(cars, vel, length, vmax, p, rng)


if __name__ == "__main__":
    args = [float(a) for a in sys.argv[1:]]
    main(density=args[0]) if args else main()
