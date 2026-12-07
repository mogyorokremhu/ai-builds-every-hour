"""Alliteration finder: reports runs of consecutive words sharing an initial letter.

Usage: python alliteration.py "Peter Piper picked a peck of pickled peppers"
"""
import re
import sys

SKIP = {"a", "an", "the", "of", "and", "in", "to", "on"}


def find_runs(line: str, min_len: int = 2) -> list[list[str]]:
    """Return runs (>= min_len) of words with the same first letter; small words may sit inside a run."""
    words = re.findall(r"[A-Za-z']+", line)
    runs: list[list[str]] = []
    cur: list[str] = []
    for w in words:
        if w.lower() in SKIP and cur:
            continue
        if cur and cur[-1][0].lower() == w[0].lower():
            cur.append(w)
        else:
            if len(cur) >= min_len:
                runs.append(cur)
            cur = [w]
    if len(cur) >= min_len:
        runs.append(cur)
    return runs


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "Peter Piper picked a peck of pickled peppers"
    for run in find_runs(text):
        print(f"{run[0][0].upper()}: {' '.join(run)}")
