"""Convert text to Unicode small-caps and spaced-out letters.

Usage: python smallcaps.py "some text"
"""
import sys

_SMALL = dict(zip("abcdefghijklmnopqrstuvwxyz", "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢ"))


def small_caps(text: str) -> str:
    """Map lowercase letters to small-cap glyphs, leave the rest alone."""
    return "".join(_SMALL.get(c, c) for c in text)


def letterspace(text: str, gap: int = 1) -> str:
    """Insert gap spaces between letters; words are separated by wider gaps."""
    words = text.split()
    return (" " * (gap + 2)).join((" " * gap).join(w) for w in words)


if __name__ == "__main__":
    s = " ".join(sys.argv[1:]) or "The quick brown fox"
    print(small_caps(s))
    print(letterspace(s.upper()))
