"""Toy taphonomy: chance a dead organism fossilizes, as a product of survival stages."""
import random

STAGES = [("escapes scavengers", 0.3), ("rapid burial", 0.2), ("mineral replacement", 0.1),
          ("survives erosion/tectonics", 0.05), ("gets found", 0.01)]


def simulate(n: int = 200000, seed: int = 4) -> dict:
    rng = random.Random(seed)
    reached = [0] * (len(STAGES) + 1)
    for _ in range(n):
        for i, (_, p) in enumerate(STAGES):
            if rng.random() >= p:
                break
            reached[i + 1] += 1
        reached[0] += 1
    return {"n": n, "reached": reached}


if __name__ == "__main__":
    r = simulate()
    print(f"organisms: {r['n']}")
    for (name, p), c in zip(STAGES, r["reached"][1:]):
        print(f"  after '{name}' (p={p}): {c}")
