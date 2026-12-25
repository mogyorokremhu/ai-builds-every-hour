"""Detect a Life glider by evolving it 4 generations and checking it shifts by (1,1)."""


def step(cells):
    from collections import Counter
    c = Counter((x + dx, y + dy) for x, y in cells for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy)
    return {p for p, n in c.items() if n == 3 or (n == 2 and p in cells)}


def is_glider(cells):
    cur = set(cells)
    for _ in range(4):
        cur = step(cur)
    return cur == {(x + 1, y + 1) for x, y in cells}


if __name__ == "__main__":
    glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
    blinker = {(0, 1), (1, 1), (2, 1)}
    print("glider moves diagonally:", is_glider(glider))
    print("blinker moves diagonally:", is_glider(blinker))
    g = glider
    for i in range(5):
        print(i * 4, sorted(g))
        for _ in range(4):
            g = step(g)
