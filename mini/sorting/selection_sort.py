"""Selection sort and its bidirectional (double-ended) variant, with swap counting."""
import random


def selection_sort(a: list) -> tuple[list, int]:
    """Return (sorted copy, swaps). At most n-1 swaps."""
    arr, swaps = list(a), 0
    for i in range(len(arr) - 1):
        m = min(range(i, len(arr)), key=arr.__getitem__)
        if m != i:
            arr[i], arr[m] = arr[m], arr[i]
            swaps += 1
    return arr, swaps


def double_selection_sort(a: list) -> tuple[list, int]:
    """Place the min and max each pass, halving the number of passes."""
    arr, swaps = list(a), 0
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mn = min(range(lo, hi + 1), key=arr.__getitem__)
        arr[lo], arr[mn] = arr[mn], arr[lo]
        swaps += mn != lo
        mx = max(range(lo, hi + 1), key=arr.__getitem__)
        arr[hi], arr[mx] = arr[mx], arr[hi]
        swaps += mx != hi
        lo, hi = lo + 1, hi - 1
    return arr, swaps


if __name__ == "__main__":
    data = random.sample(range(100), 12)
    print(data)
    for f in (selection_sort, double_selection_sort):
        out, s = f(data)
        assert out == sorted(data)
        print(f.__name__, out, "swaps:", s)
