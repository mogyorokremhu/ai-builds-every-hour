"""Gronsfeld cipher: Vigenere with a numeric key (digits are the shifts). -d decrypts."""
import sys


def crypt(text: str, key: str, decrypt: bool = False) -> str:
    if not key.isdigit():
        raise ValueError("key must be digits")
    out, i = [], 0
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            s = int(key[i % len(key)]) * (-1 if decrypt else 1)
            out.append(chr((ord(ch) - base + s) % 26 + base))
            i += 1
        else:
            out.append(ch)
    return "".join(out)


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "-d"]
    text = args[0] if args else "Attack at dawn"
    key = args[1] if len(args) > 1 else "31415"
    print(crypt(text, key, "-d" in sys.argv))


if __name__ == "__main__":
    main()
