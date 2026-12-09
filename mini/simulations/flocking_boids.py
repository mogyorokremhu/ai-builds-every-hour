"""Boids flocking (separation, alignment, cohesion) on a torus; prints the order parameter over time. Usage: python flocking_boids.py [boids] [steps] [seed]"""
import math
import random
import sys


def order(boids):
    sx = sum(math.cos(b[2]) for b in boids)
    sy = sum(math.sin(b[2]) for b in boids)
    return math.hypot(sx, sy) / len(boids)


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 2)
    size, radius, speed = 20.0, 3.0, 0.3
    boids = [[rng.random() * size, rng.random() * size, rng.random() * math.tau] for _ in range(n)]
    for t in range(steps + 1):
        if t % (steps // 10 or 1) == 0:
            print(f"step {t:4d}  alignment {order(boids):.2f}  " + "#" * int(order(boids) * 30))
        heads = []
        for b in boids:
            sx = sy = 0.0
            for o in boids:
                dx = (o[0] - b[0] + size / 2) % size - size / 2
                dy = (o[1] - b[1] + size / 2) % size - size / 2
                if o is not b and dx * dx + dy * dy < radius * radius:
                    sx += math.cos(o[2]); sy += math.sin(o[2])
            heads.append(math.atan2(sy, sx) + rng.gauss(0, 0.15) if sx or sy else b[2] + rng.gauss(0, 0.15))
        for b, h in zip(boids, heads):
            b[2] = h
            b[0] = (b[0] + speed * math.cos(h)) % size
            b[1] = (b[1] + speed * math.sin(h)) % size


if __name__ == "__main__":
    main()
