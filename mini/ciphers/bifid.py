"""Bifid cipher: Polybius coordinates fractionated across the whole message (I/J merged). -d decrypts."""
import sys

ALPHA = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def square(key: str) -> str:
    seen = ""
    for ch in key.upper().replace("J", "I") + ALPHA:
        if ch in ALPHA and ch not in seen:
            seen += ch
    return seen


def crypt(text: str, key: str = "", decrypt: bool = False) -> str:
    sq = square(key)
    t = [c for c in text.upper().replace("J", "I") if c in ALPHA]
    coords = [divmod(sq.index(c), 5) for c in t]
    if not decrypt:
        seq = [r for r, _ in coords] + [c for _, c in coords]
        return "".join(sq[seq[i] * 5 + seq[i + 1]] for i in range(0, len(seq), 2))
    seq = [v for r, c in coords for v in (r, c)]
    n = len(t)
    rows, cols = seq[:n], seq[n:]
    return "".join(sq[r * 5 + c] for r, c in zip(rows, cols))


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "-d"]
    text = args[0] if args else "FLEEATONCE"
    key = args[1] if len(args) > 1 else "BGWKZ"
    print(crypt(text, key, "-d" in sys.argv))


if __name__ == "__main__":
    main()
