"""Count how many ways a word list can fill a slot pattern and report the tightest slots."""
import re

WORDS = ["cat", "car", "cot", "cut", "bat", "bar", "tar", "tan", "can", "cab", "art", "rat", "oat", "oar"]


def matches(pattern: str, words=WORDS) -> list[str]:
    rx = re.compile("^" + pattern.lower().replace("_", ".") + "$")
    return [w for w in words if rx.match(w)]


def tightest(patterns: list[str], words=WORDS) -> list[tuple[str, int]]:
    return sorted(((p, len(matches(p, words))) for p in patterns), key=lambda t: (t[1], t[0]))


if __name__ == "__main__":
    for p, n in tightest(["c_t", "_a_", "o__", "_ar", "z__"]):
        print(f"{p}: {n} fits {matches(p)}")
