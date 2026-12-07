"""Check a bingo card for winning lines against a set of called numbers."""

Card = list[list[int | None]]


def marked(card: Card, called: set[int]) -> list[list[bool]]:
    return [[v is None or v in called for v in row] for row in card]


def lines() -> list[list[tuple[int, int]]]:
    out = [[(r, c) for c in range(5)] for r in range(5)]
    out += [[(r, c) for r in range(5)] for c in range(5)]
    out.append([(i, i) for i in range(5)])
    out.append([(i, 4 - i) for i in range(5)])
    return out


def winning_lines(card: Card, called: set[int]) -> int:
    m = marked(card, called)
    return sum(all(m[r][c] for r, c in ln) for ln in lines())


def blackout(card: Card, called: set[int]) -> bool:
    return all(all(row) for row in marked(card, called))


if __name__ == "__main__":
    card = [[1, 16, 31, 46, 61], [2, 17, 32, 47, 62], [3, 18, None, 48, 63],
            [4, 19, 33, 49, 64], [5, 20, 34, 50, 65]]
    assert winning_lines(card, set()) == 0
    assert winning_lines(card, {1, 16, 31, 46, 61}) == 1
    assert winning_lines(card, {3, 18, 48, 63}) == 1  # middle row via free space
    assert winning_lines(card, {1, 17, 49, 65}) == 1  # diagonal through free
    assert not blackout(card, {1})
    print("ok")
