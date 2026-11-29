"""DJB2 and SDBM string hashes with a bucket-distribution check."""


def djb2(s: str) -> int:
    h = 5381
    for c in s.encode():
        h = ((h << 5) + h + c) & 0xFFFFFFFF
    return h


def sdbm(s: str) -> int:
    h = 0
    for c in s.encode():
        h = (c + (h << 6) + (h << 16) - h) & 0xFFFFFFFF
    return h


if __name__ == "__main__":
    assert djb2("") == 5381
    assert djb2("a") == 5381 * 33 + 97
    words = [f"key{i}" for i in range(1000)]
    for fn in (djb2, sdbm):
        buckets = [0] * 16
        for w in words:
            buckets[fn(w) % 16] += 1
        print(fn.__name__, buckets, "max/min:", max(buckets), min(buckets))
