"""Narcissistic (Armstrong) numbers: n equals the sum of its digits each raised to the digit count."""


def is_narcissistic(n: int) -> bool:
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)


def find(limit: int) -> list[int]:
    return [n for n in range(1, limit) if is_narcissistic(n)]


if __name__ == "__main__":
    result = find(100000)
    print(result)
    assert 153 in result and 9474 in result and 92727 in result
    print("ok")
