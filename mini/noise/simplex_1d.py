"""1D simplex-style noise plotted as an ASCII waveform. Usage: python simplex_1d.py [seed]"""
import random
import sys


def make_noise(seed: int = 1):
    """Return f(x) -> value in about [-1, 1] using random gradients and a (1-x^2)^4 kernel."""
    rng = random.Random(seed)
    grads = [rng.uniform(-1, 1) for _ in range(256)]

    def f(x: float) -> float:
        i0 = int(x // 1)
        total = 0.0
        for i in (i0, i0 + 1):
            d = x - i
            t = 1 - d * d
            if t > 0:
                total += t ** 4 * grads[i & 255] * d
        return total * 8

    return f


def plot(seed: int = 1, w: int = 70, h: int = 15) -> str:
    f = make_noise(seed)
    grid = [[" "] * w for _ in range(h)]
    for c in range(w):
        v = max(-1.0, min(1.0, f(c * 0.12)))
        grid[int((1 - v) / 2 * (h - 1))][c] = "*"
    return "\n".join("".join(r) for r in grid)


if __name__ == "__main__":
    print(plot(int(sys.argv[1]) if len(sys.argv) > 1 else 1))
