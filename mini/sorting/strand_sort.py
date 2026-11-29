"""Strand sort: repeatedly pull an ascending strand out of the input and merge it into the result."""
import random


def merge(a: list, b: list) -> list:
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


def strand_sort(items: list) -> list:
    rest = list(items)
    result: list = []
    while rest:
        strand = [rest.pop(0)]
        remaining = []
        for x in rest:
            if x >= strand[-1]:
                strand.append(x)
            else:
                remaining.append(x)
        rest = remaining
        result = merge(result, strand)
    return result


if __name__ == "__main__":
    for n in (0, 1, 10, 100):
        data = [random.randint(0, 30) for _ in range(n)]
        assert strand_sort(data) == sorted(data)
    print("strand sort ok:", strand_sort([3, 1, 4, 1, 5, 9, 2, 6]))
