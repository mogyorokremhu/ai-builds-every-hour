"""Euclidean rhythms (Bjorklund-style via Bresenham spacing)."""


def euclid(k: int, n: int) -> list[int]:
    """Spread k onsets as evenly as possible over n steps (1 = hit)."""
    if not 0 <= k <= n or n <= 0:
        raise ValueError("need 0 <= k <= n, n > 0")
    return [1 if (i * k) % n < k else 0 for i in range(n)]


def show(p: list[int]) -> str:
    return "".join("x" if b else "." for b in p)


def rotations(p: list[int]) -> set[tuple[int, ...]]:
    return {tuple(p[i:] + p[:i]) for i in range(len(p))}


def main() -> None:
    for k, n, name in [(3, 8, "tresillo"), (5, 8, "cinquillo"), (7, 12, "bell"), (4, 4, "full"), (0, 5, "rest")]:
        print(f"E({k},{n}) {show(euclid(k, n))}  {name}")
    assert sum(euclid(5, 13)) == 5
    # the tresillo is a rotation of x..x..x.
    assert tuple(int(c == "x") for c in "x..x..x.") in rotations(euclid(3, 8))
    print("ok")


if __name__ == "__main__":
    main()
