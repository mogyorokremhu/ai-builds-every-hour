"""Label each row of a touch as handstroke or backstroke (rounds is a handstroke)."""


def strokes(num_rows: int) -> list[str]:
    """Alternating stroke labels starting with handstroke."""
    return ["hand" if i % 2 == 0 else "back" for i in range(num_rows)]


def print_touch(rows: list[tuple[int, ...]]) -> None:
    for label, row in zip(strokes(len(rows)), rows):
        print(f"{label:4} {''.join(map(str, row))}")


if __name__ == "__main__":
    print_touch([(1, 2, 3, 4), (2, 1, 4, 3), (2, 4, 1, 3), (4, 2, 3, 1)])
