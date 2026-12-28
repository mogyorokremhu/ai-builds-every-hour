"""Jacobsthal numbers J(n) = J(n-1) + 2*J(n-2) and the closed form (2^n - (-1)^n) / 3."""


def jacobsthal(n: int) -> list[int]:
    j = [0, 1]
    while len(j) < n:
        j.append(j[-1] + 2 * j[-2])
    return j[:n]


def closed_form(k: int) -> int:
    return (2 ** k - (-1) ** k) // 3


if __name__ == "__main__":
    seq = jacobsthal(15)
    assert seq == [closed_form(k) for k in range(15)]
    print(seq)
