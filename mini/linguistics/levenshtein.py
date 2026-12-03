"""Edit distance between words, plus closest-match lookup."""
import sys


def distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def closest(word: str, candidates: list[str]) -> str:
    return min(candidates, key=lambda c: distance(word, c))


if __name__ == "__main__":
    print(distance("kitten", "sitting"))
    print(closest("helo", ["hello", "help", "world", "halo"]))
    if len(sys.argv) == 3:
        print(distance(sys.argv[1], sys.argv[2]))
