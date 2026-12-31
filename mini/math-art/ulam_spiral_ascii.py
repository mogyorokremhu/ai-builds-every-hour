"""Ulam spiral: write integers in a square spiral and mark the primes."""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main(size: int = 41) -> None:
    grid = [[" "] * size for _ in range(size)]
    x = y = size // 2
    dx, dy, run, n = 1, 0, 1, 1
    while n <= size * size:
        for _ in range(2):
            for _ in range(run):
                if 0 <= x < size and 0 <= y < size:
                    grid[y][x] = "#" if is_prime(n) else "."
                x, y, n = x + dx, y + dy, n + 1
            dx, dy = -dy, dx
        run += 1
    print("\n".join("".join(r) for r in grid))


if __name__ == "__main__":
    main()
