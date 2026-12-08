"""Stochastic L-system: each symbol picks among weighted productions; seeded for repeatability."""
import random

RULES = {"F": [(0.5, "F[+F]F[-F]F"), (0.3, "F[+F]F"), (0.2, "F[-F]F")]}


def step(s: str, rng: random.Random) -> str:
    out = []
    for c in s:
        opts = RULES.get(c)
        if opts:
            out.append(rng.choices([o for _, o in opts], weights=[w for w, _ in opts])[0])
        else:
            out.append(c)
    return "".join(out)


def grow(seed: int, n: int) -> str:
    rng, s = random.Random(seed), "F"
    for _ in range(n):
        s = step(s, rng)
    return s


if __name__ == "__main__":
    for seed in range(4):
        s = grow(seed, 4)
        print(f"seed {seed}: length {len(s):5d}  branches {s.count('['):4d}")
    assert grow(1, 3) == grow(1, 3)
    print("deterministic per seed: ok")
