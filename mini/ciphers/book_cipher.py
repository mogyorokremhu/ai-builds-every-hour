"""Book cipher: each word of the message becomes (line, word) coordinates from a shared book text.
Usage: python book_cipher.py [-d] book.txt "message"   (decrypt takes 'L:W L:W ...' coordinates)
Words missing from the book are encoded letter by letter with 0:<letter>."""
import sys


def index(book: str) -> dict[str, tuple[int, int]]:
    """First position (1-based line, word) of every lower-cased word."""
    table: dict[str, tuple[int, int]] = {}
    for ln, line in enumerate(book.splitlines(), 1):
        for wn, word in enumerate(line.split(), 1):
            table.setdefault(word.strip(".,;:!?\"'()").lower(), (ln, wn))
    return table


def encrypt(book: str, text: str) -> str:
    table = index(book)
    out = []
    for word in text.lower().split():
        if word in table:
            out.append("%d:%d" % table[word])
        else:
            out.extend(f"0:{c}" for c in word if c.isalpha())
    return " ".join(out)


def decrypt(book: str, code: str) -> str:
    lines = [l.split() for l in book.splitlines()]
    words, letters = [], ""
    for tok in code.split():
        a, b = tok.split(":")
        if a == "0":
            letters += b
            continue
        if letters:
            words.append(letters)
            letters = ""
        words.append(lines[int(a) - 1][int(b) - 1].strip(".,;:!?\"'()").lower())
    if letters:
        words.append(letters)
    return " ".join(words)


if __name__ == "__main__":
    args = sys.argv[1:]
    dec = bool(args and args[0] == "-d")
    if dec:
        args = args[1:]
    book = open(args[0]).read()
    print((decrypt if dec else encrypt)(book, args[1]))
