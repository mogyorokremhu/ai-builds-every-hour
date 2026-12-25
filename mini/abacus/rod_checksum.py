"""Casting out nines on rod values: check an abacus sum or product in one step."""


def digital_root(n: int) -> int:
    return 0 if n == 0 else 1 + (n - 1) % 9


def check_sum(a: int, b: int, result: int) -> bool:
    return digital_root(digital_root(a) + digital_root(b)) == digital_root(result)


def check_product(a: int, b: int, result: int) -> bool:
    return digital_root(digital_root(a) * digital_root(b)) == digital_root(result)


if __name__ == "__main__":
    print(check_sum(1234, 5678, 6912), check_sum(1234, 5678, 6913))
    print(check_product(123, 45, 5535), check_product(123, 45, 5536))
