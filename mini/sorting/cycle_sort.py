"""Cycle sort: in-place sort that minimises the number of writes to the array."""
import random


def cycle_sort(a: list) -> tuple[list, int]:
    """Return (sorted copy, number of writes performed)."""
    arr = list(a)
    writes = 0
    for start in range(len(arr) - 1):
        item = arr[start]
        pos = start + sum(1 for x in arr[start + 1:] if x < item)
        if pos == start:
            continue
        while item == arr[pos]:
            pos += 1
        arr[pos], item = item, arr[pos]
        writes += 1
        while pos != start:
            pos = start + sum(1 for x in arr[start + 1:] if x < item)
            while item == arr[pos]:
                pos += 1
            arr[pos], item = item, arr[pos]
            writes += 1
    return arr, writes


if __name__ == "__main__":
    rng = random.Random(7)
    for _ in range(200):
        data = [rng.randint(-20, 20) for _ in range(rng.randint(0, 30))]
        out, w = cycle_sort(data)
        assert out == sorted(data), data
        assert w <= len(data)
    print(cycle_sort([5, 2, 9, 2, 1, 5]))
    print("cycle_sort OK")
