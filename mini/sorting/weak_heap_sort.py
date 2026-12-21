"""Heap-like 'weak heap' sort: fewer comparisons than a binary heap sort (about n log n - 0.9n)."""
import random


def weak_heap_sort(a: list) -> tuple[list, int]:
    """Return (sorted copy, comparisons) using a weak heap with reverse bits."""
    n = len(a)
    arr = list(a)
    if n < 2:
        return arr, 0
    rbit = [0] * n
    cmps = 0

    def d_ancestor(j: int) -> int:
        while j & 1 == rbit[j >> 1]:
            j >>= 1
        return j >> 1

    def join(i: int, j: int) -> None:
        nonlocal cmps
        cmps += 1
        if arr[i] < arr[j]:
            arr[i], arr[j] = arr[j], arr[i]
            rbit[j] ^= 1

    for j in range(n - 1, 0, -1):
        join(d_ancestor(j), j)
    for m in range(n - 1, 1, -1):
        arr[0], arr[m] = arr[m], arr[0]
        x = 1
        while 2 * x + rbit[x] < m:
            x = 2 * x + rbit[x]
        while x > 0:
            join(0, x)
            x >>= 1
    arr[0], arr[1] = arr[1], arr[0]
    return arr, cmps


if __name__ == "__main__":
    for n in (1, 2, 3, 10, 200):
        data = random.sample(range(1000), n)
        out, c = weak_heap_sort(data)
        assert out == sorted(data), (n, out)
        print(f"n={n:4d} comparisons={c}")
