"""Bitonic sort: a sorting network (data-independent comparisons), for power-of-two sizes."""
import random


def bitonic_sort(a: list, ascending: bool = True) -> list:
    """Return a sorted copy; pads with +inf to a power of two, then strips padding."""
    n = len(a)
    size = 1
    while size < n:
        size *= 2
    pad = float("inf")
    arr = list(a) + [pad] * (size - n)

    def merge(lo: int, cnt: int, asc: bool) -> None:
        if cnt > 1:
            k = cnt // 2
            for i in range(lo, lo + k):
                if (arr[i] > arr[i + k]) == asc:
                    arr[i], arr[i + k] = arr[i + k], arr[i]
            merge(lo, k, asc)
            merge(lo + k, k, asc)

    def sort(lo: int, cnt: int, asc: bool) -> None:
        if cnt > 1:
            k = cnt // 2
            sort(lo, k, True)
            sort(lo + k, k, False)
            merge(lo, cnt, asc)

    sort(0, size, True)
    res = arr[:n]
    return res if ascending else res[::-1]


if __name__ == "__main__":
    for n in (0, 1, 5, 8, 13, 64):
        data = [random.randint(-50, 50) for _ in range(n)]
        assert bitonic_sort(data) == sorted(data)
        assert bitonic_sort(data, False) == sorted(data, reverse=True)
    print("bitonic sort ok:", bitonic_sort([5, 2, 9, 1, 7, 3]))
