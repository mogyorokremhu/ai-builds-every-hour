"""Four-square cipher: two keyed squares plus two standard squares (I/J merged). -d decrypts."""
import sys

ALPHA = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def square(key: str) -> str:
    seen = ""
    for ch in (key.upper().replace("J", "I") + ALPHA):
        if ch in ALPHA and ch not in seen:
            seen += ch
    return seen


def clean(text: str) -> str:
    return "".join(c for c in text.upper().replace("J", "I") if c in ALPHA)


def crypt(text: str, k1: str, k2: str, decrypt: bool = False) -> str:
    tl, br = square(k1), square(k2)
    std = ALPHA
    t = clean(text)
    if len(t) % 2:
        t += "X"
    out = []
    for a, b in zip(t[::2], t[1::2]):
        if not decrypt:
            ra, ca = divmod(std.index(a), 5)
            rb, cb = divmod(std.index(b), 5)
            out += [tl[ra * 5 + cb], br[rb * 5 + ca]]
        else:
            ra, cb = divmod(tl.index(a), 5)
            rb, ca = divmod(br.index(b), 5)
            out += [std[ra * 5 + ca], std[rb * 5 + cb]]
    return "".join(out)


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "-d"]
    dec = "-d" in sys.argv
    text = args[0] if args else "HELPMEOBIWANKENOBI"
    k1 = args[1] if len(args) > 1 else "EXAMPLE"
    k2 = args[2] if len(args) > 2 else "KEYWORD"
    print(crypt(text, k1, k2, dec))


if __name__ == "__main__":
    main()
