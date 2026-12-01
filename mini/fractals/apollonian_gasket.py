"""Apollonian gasket via Descartes' circle theorem: curvature lists and ASCII plot."""
import math


def descartes(k1, k2, k3):
    """Return the two curvatures tangent to three mutually tangent circles."""
    s = k1 + k2 + k3
    r = 2 * math.sqrt(k1 * k2 + k2 * k3 + k1 * k3)
    return s + r, s - r


def curvatures(depth: int = 4, base=(-1, 2, 2)) -> list:
    """Integer curvatures of the classic (-1, 2, 2, 3) gasket down to `depth` generations."""
    out = list(base) + [3]
    quads = [tuple(sorted(list(base) + [3]))]
    for _ in range(depth):
        nxt = []
        for q in quads:
            for i in range(4):
                a, b, c = (q[j] for j in range(4) if j != i)
                new = 2 * (a + b + c) - q[i]
                if new > max(q):
                    out.append(new)
                    t = list(q)
                    t[i] = new
                    nxt.append(tuple(sorted(t)))
        quads = nxt
    return out


def plot(w: int = 61, h: int = 31, iters: int = 4) -> str:
    """Plot circles using complex Descartes: start with outer unit circle and two radius-1/2 circles."""
    circles = [(-1.0, 0j), (2.0, -0.5 + 0j), (2.0, 0.5 + 0j)]

    def third(c1, c2, c3):
        (k1, z1), (k2, z2), (k3, z3) = c1, c2, c3
        ks = k1 + k2 + k3
        kr = 2 * math.sqrt(k1 * k2 + k2 * k3 + k3 * k1)
        zs = k1 * z1 + k2 * z2 + k3 * z3
        zr = 2 * complex(k1 * z1 * k2 * z2 + k2 * z2 * k3 * z3 + k3 * z3 * k1 * z1) ** 0.5
        res = []
        for sign in (1, -1):
            k = ks + sign * kr
            res.append((k, (zs + sign * zr) / k))
        return res

    cand = third(*circles)
    circles += [c for c in cand if c[0] > 0 and all(abs(c[1] - d[1]) > 1e-6 for d in circles)][:2]
    quads = [(circles[0], circles[1], circles[2], c) for c in circles[3:]]
    for _ in range(iters):
        nxt = []
        for q in quads:
            for i in range(4):
                others = [q[j] for j in range(4) if j != i]
                k = 2 * sum(o[0] for o in others) - q[i][0]
                z = (2 * sum(o[0] * o[1] for o in others) - q[i][0] * q[i][1]) / k
                new = (k, z)
                circles.append(new)
                nxt.append(tuple(new if j == i else q[j] for j in range(4)))
        quads = nxt[:200]
    grid = [[" "] * w for _ in range(h)]
    for k, z in circles:
        r = abs(1 / k)
        for t in range(int(40 * r) + 12):
            a = 2 * math.pi * t / (int(40 * r) + 12)
            x, y = z.real + r * math.cos(a), z.imag + r * math.sin(a)
            col, row = round((x + 1) / 2 * (w - 1)), round((1 - y) / 2 * (h - 1))
            if 0 <= col < w and 0 <= row < h:
                grid[row][col] = "o"
    return "\n".join("".join(r) for r in grid)


if __name__ == "__main__":
    print(descartes(2, 2, -1))
    print(curvatures(2)[:12])
    print(plot())
