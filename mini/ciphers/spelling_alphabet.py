"""Encode text as NATO spelling-alphabet words and decode them back.
Usage: python spelling_alphabet.py [-d] "text" """
import sys

WORDS = ("Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett Kilo Lima Mike November "
         "Oscar Papa Quebec Romeo Sierra Tango Uniform Victor Whiskey Xray Yankee Zulu").split()
TO = {w[0]: w for w in WORDS}
FROM = {w.upper(): w[0] for w in WORDS}


def encode(text: str) -> str:
    return " ".join(TO[c] for c in text.upper() if c in TO)


def decode(text: str) -> str:
    return "".join(FROM.get(w.upper(), "?") for w in text.split())


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "-d":
        print(decode(" ".join(a[1:])))
    else:
        print(encode(" ".join(a) or "hello"))
