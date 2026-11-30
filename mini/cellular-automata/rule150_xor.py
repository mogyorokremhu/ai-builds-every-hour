"""Rule 150 (XOR of left, centre, right): linear, so it superposes like waves."""
import sys


def step(cells):
    n = len(cells)
    return [cells[(i - 1) % n] ^ cells[i] ^ cells[(i + 1) % n] for i in range(n)]


def run(cells, gens):
    rows = [cells]
    for _ in range(gens):
        rows.append(step(rows[-1]))
    return rows


if __name__ == "__main__":
    gens = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    w = 2 * gens + 3
    a = [0] * w
    a[w // 2] = 1
    rows = run(a, gens)
    for r in rows:
        print("".join("#" if c else "." for c in r))
    # linearity check: f(a xor b) == f(a) xor f(b)
    b = [(i * 7 + 3) % 5 == 0 and 1 or 0 for i in range(w)]
    ab = [x ^ y for x, y in zip(a, b)]
    assert step(ab) == [x ^ y for x, y in zip(step(a), step(b))]
    print("linearity verified")
