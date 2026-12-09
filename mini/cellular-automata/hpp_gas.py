"""HPP lattice gas: particles move N/E/S/W and collide head-on (turn 90 degrees). Conserves particles and momentum."""
import random

N, E, S, W = 1, 2, 4, 8


def step(g):
    h, w = len(g), len(g[0])
    # collision: exactly N+S or exactly E+W -> rotate
    c = [[{N | S: E | W, E | W: N | S}.get(v, v) for v in row] for row in g]
    out = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            v = c[y][x]
            if v & N: out[(y - 1) % h][x] |= N
            if v & S: out[(y + 1) % h][x] |= S
            if v & E: out[y][(x + 1) % w] |= E
            if v & W: out[y][(x - 1) % w] |= W
    return out


def count(g):
    return sum(bin(v).count("1") for r in g for v in r)


def momentum(g):
    px = sum(((v & E) > 0) - ((v & W) > 0) for r in g for v in r)
    py = sum(((v & S) > 0) - ((v & N) > 0) for r in g for v in r)
    return px, py


if __name__ == "__main__":
    rng = random.Random(3)
    g = [[rng.choice([0, 1, 2, 4, 8, 5, 10, 15]) for _ in range(24)] for _ in range(12)]
    n0, p0 = count(g), momentum(g)
    for t in range(50):
        g = step(g)
    assert count(g) == n0 and momentum(g) == p0
    print(f"after 50 steps: particles={count(g)} (kept {n0}), momentum={momentum(g)} (kept {p0})")
