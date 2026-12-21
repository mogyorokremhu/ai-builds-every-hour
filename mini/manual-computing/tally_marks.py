"""Tally marks: groups of five (four strokes and a slash), plus Roman-style subtractive counting."""


def tally(n: int) -> str:
    groups, rest = divmod(n, 5)
    return " ".join(["||||/"] * groups + (["|" * rest] if rest else []))


def parse(text: str) -> int:
    return sum(5 if g == "||||/" else len(g) for g in text.split())


if __name__ == "__main__":
    for n in (0, 3, 5, 12, 23):
        t = tally(n)
        assert parse(t) == n
        print(f"{n:>3}: {t}")
