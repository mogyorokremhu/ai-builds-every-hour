"""Print the braille dot patterns for digits 0-9 and the letters a-j."""
DOTS = {"a": (1,), "b": (1, 2), "c": (1, 4), "d": (1, 4, 5), "e": (1, 5),
        "f": (1, 2, 4), "g": (1, 2, 4, 5), "h": (1, 2, 5), "i": (2, 4), "j": (2, 4, 5)}


def cell(dots: tuple[int, ...]) -> str:
    return chr(0x2800 + sum(1 << (d - 1) for d in dots))


def main() -> None:
    for i, (letter, dots) in enumerate(DOTS.items()):
        print(f"{letter} / {(i + 1) % 10}  dots {''.join(map(str, dots)):5} {cell(dots)}")


if __name__ == "__main__":
    main()
