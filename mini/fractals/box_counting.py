"""Box-counting dimension estimate of the Sierpinski triangle (expected log3/log2 ~ 1.585)."""
import math


def sierpinski(n):
    return {(x, y) for x in range(2 ** n) for y in range(2 ** n) if x & y == 0}


def box_dimension(points, n):
    size = 2 ** n
    xs, ys = [], []
    for k in range(1, n):
        s = 2 ** k
        boxes = {(x // s, y // s) for x, y in points}
        xs.append(math.log(size / s))
        ys.append(math.log(len(boxes)))
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)


if __name__ == "__main__":
    d = box_dimension(sierpinski(8), 8)
    print(f"{d:.4f} vs {math.log(3) / math.log(2):.4f}")
    assert abs(d - math.log(3) / math.log(2)) < 0.02
    print("ok")
