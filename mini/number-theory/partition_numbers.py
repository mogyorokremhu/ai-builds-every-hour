"""Integer partitions p(n) via Euler's pentagonal number theorem (python partition_numbers.py 100)."""
import sys


def partitions(limit: int) -> list[int]:
    """Return [p(0), ..., p(limit)] using the pentagonal recurrence."""
    p = [1] + [0] * limit
    for n in range(1, limit + 1):
        total, k = 0, 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sign = 1 if k % 2 else -1
            total += sign * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n:
                total += sign * p[n - g2]
            k += 1
        p[n] = total
    return p


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    p = partitions(n)
    print("p(0..10) =", p[:11])
    print(f"p({n}) = {p[n]}")
    assert partitions(100)[100] == 190569292
