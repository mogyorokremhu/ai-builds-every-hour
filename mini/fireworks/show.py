"""Tiny ASCII fireworks show: shells rise, burst into sparks and fall under gravity."""
import random

W, H = 60, 20


def run(seed: int = 4, frames: int = 40) -> list[str]:
    rnd = random.Random(seed)
    shells = [[rnd.randint(10, W - 10), H - 1, rnd.randint(8, 14), rnd.randint(0, 15)] for _ in range(4)]
    sparks: list[list[float]] = []
    out = []
    for f in range(frames):
        g = [[" "] * W for _ in range(H)]
        for s in shells:
            if f < s[3]:
                continue
            if s[1] > H - s[2]:
                s[1] -= 1
                if 0 <= s[1] < H:
                    g[s[1]][s[0]] = "|"
            elif s[2] > 0:
                s[2] = -1
                for _ in range(14):
                    sparks.append([s[0], s[1], rnd.uniform(-2, 2), rnd.uniform(-1.5, 1), 6])
        for p in sparks[:]:
            p[0] += p[2]; p[1] += p[3]; p[3] += 0.15; p[4] -= 1
            if p[4] <= 0:
                sparks.remove(p)
            elif 0 <= int(p[1]) < H and 0 <= int(p[0]) < W:
                g[int(p[1])][int(p[0])] = "*"
        out.append("\n".join("".join(r) for r in g))
    return out


if __name__ == "__main__":
    fr = run()
    assert len(fr) == 40 and any("*" in f for f in fr)
    print(fr[25])
