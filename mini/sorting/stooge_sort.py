"""Stooge sort: deliberately slow recursive sort, O(n^2.71); counts recursive calls."""
import random


def stooge_sort(a: list) -> tuple[list, int]:
    """Return (sorted copy, number of recursive calls made)."""
    arr = list(a)
    calls = 0

    def rec(i: int, j: int) -> None:
        nonlocal calls
        calls += 1
        if arr[i] > arr[j]:
            arr[i], arr[j] = arr[j], arr[i]
        if j - i + 1 > 2:
            t = (j - i + 1) // 3
            rec(i, j - t)
            rec(i + t, j)
            rec(i, j - t)

    if len(arr) > 1:
        rec(0, len(arr) - 1)
    return arr, calls


if __name__ == "__main__":
    rng = random.Random(11)
    for _ in range(100):
        data = [rng.randint(0, 30) for _ in range(rng.randint(0, 25))]
        assert stooge_sort(data)[0] == sorted(data)
    for n in (5, 10, 20):
        print(n, "elements ->", stooge_sort(list(range(n, 0, -1)))[1], "calls")
    print("stooge_sort OK")
