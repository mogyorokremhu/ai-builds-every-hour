"""Check lipograms (text avoiding a letter) and find which letters a text omits."""
import string
import sys


def missing_letters(text: str) -> str:
    return "".join(sorted(set(string.ascii_lowercase) - set(text.lower())))


def is_lipogram(text: str, letter: str) -> bool:
    return letter.lower() not in text.lower()


def is_pangram(text: str) -> bool:
    return not missing_letters(text)


if __name__ == "__main__":
    t = " ".join(sys.argv[1:]) or "The quick brown fox jumps over the lazy dog"
    print("pangram:", is_pangram(t), "| missing:", missing_letters(t) or "-")
    print("lipogram of 'e':", is_lipogram(t, "e"))
