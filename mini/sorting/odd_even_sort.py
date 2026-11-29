"""Odd-even transposition sort: alternate compare-swaps on odd and even index pairs (parallel-friendly)."""
import random


def odd_even_sort(a: list) -> tuple[list, int]:
    """Return (sorted copy, number of rounds used)."""
    arr = list(a)
    n = len(arr)
    rounds = 0
    done = False
    while not done:
        done = True
        for start in (0, 1):
            swapped = False
            for i in range(start, n - 1, 2):
                if arr[i] > arr[i + 1]:
                    arr[i], arr[i + 1] = arr[i + 1], arr[i]
                    swapped = True
            rounds += 1
            if swapped:
                done = False
    return arr, rounds


if __name__ == "__main__":
    for n in (0, 1, 2, 15, 50):
        data = [random.randint(-9, 9) for _ in range(n)]
        out, r = odd_even_sort(data)
        assert out == sorted(data)
        assert r <= n + 3
    print("odd-even sort ok:", odd_even_sort([4, 3, 2, 1]))
