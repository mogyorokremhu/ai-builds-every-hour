"""Ulam numbers: 1, 2, then each next term is the smallest number with exactly one
representation as a sum of two distinct earlier terms.

Run: python ulam_numbers.py
"""


def ulam(count: int) -> list[int]:
    seq = [1, 2]
    while len(seq) < count:
        n = seq[-1] + 1
        while True:
            seen = set(seq)
            ways = sum(1 for a in seq if 2 * a < n and (n - a) in seen)
            if ways == 1:
                seq.append(n)
                break
            n += 1
    return seq[:count]


if __name__ == "__main__":
    u = ulam(30)
    print(u)
    assert u[:10] == [1, 2, 3, 4, 6, 8, 11, 13, 16, 18]
    gaps = [b - a for a, b in zip(u, u[1:])]
    print("gaps:", gaps)
    print("ok")
