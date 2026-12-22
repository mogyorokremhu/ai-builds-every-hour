"""Print the 36-cell table of two-d6 outcomes with sums and their ways to roll."""
from collections import Counter


def ways() -> Counter:
    return Counter(a + b for a in range(1, 7) for b in range(1, 7))


def main() -> None:
    print("   " + " ".join(f"{b:2}" for b in range(1, 7)))
    for a in range(1, 7):
        print(f"{a:2} " + " ".join(f"{a + b:2}" for b in range(1, 7)))
    print()
    for s, n in sorted(ways().items()):
        print(f"{s:2}: {'#' * n} ({n}/36)")


if __name__ == "__main__":
    main()
