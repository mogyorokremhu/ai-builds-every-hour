"""Happy primes: primes that are also happy numbers (digit-square-sum reaches 1)."""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def is_happy(n: int) -> bool:
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


def happy_primes(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n) and is_happy(n)]


if __name__ == "__main__":
    hp = happy_primes(200)
    print(hp)
    assert hp[:8] == [7, 13, 19, 23, 31, 79, 97, 103]
