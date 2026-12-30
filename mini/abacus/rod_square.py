"""Square a number rod by rod (sum of digit-shifted partial products) with a step log."""


def square_on_rods(n: int, log: list[str] | None = None) -> int:
    """Square n by adding digit * n shifted by the digit's place, like multiply_partial but with n twice."""
    total = 0
    for place, ch in enumerate(reversed(str(n))):
        part = int(ch) * n * 10**place
        total += part
        if log is not None:
            log.append(f"digit {ch} at 10^{place}: +{part} -> {total}")
    return total


if __name__ == "__main__":
    steps: list[str] = []
    assert square_on_rods(137, steps) == 137 * 137
    assert square_on_rods(0) == 0 and square_on_rods(9) == 81
    print("\n".join(steps))
    print("ok")
