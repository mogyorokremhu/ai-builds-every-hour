"""Optimal line breaking (Knuth-Plass style, minimum raggedness) via dynamic programming.

Minimises the sum of squared trailing spaces on every line except the last.
"""
import sys

SAMPLE = ("Dynamic programming finds line breaks that look better than the greedy "
          "approach because it plans ahead instead of filling each line to the brim.")


def optimal_wrap(text: str, width: int) -> list[str]:
    words = text.split()
    n = len(words)
    INF = float("inf")
    cost = [INF] * (n + 1)
    cost[n] = 0.0
    brk = [n] * (n + 1)
    for i in range(n - 1, -1, -1):
        length = -1
        for j in range(i, n):
            length += len(words[j]) + 1
            if length > width and j > i:
                break
            slack = width - length
            if j == n - 1:
                pen = 0 if slack >= 0 else INF
            else:
                pen = slack * slack if slack >= 0 else INF
                if length > width:  # unavoidable overlong single word
                    pen = 0
            if pen + cost[j + 1] < cost[i]:
                cost[i] = pen + cost[j + 1]
                brk[i] = j + 1
    lines, i = [], 0
    while i < n:
        lines.append(" ".join(words[i:brk[i]]))
        i = brk[i]
    return lines


def greedy_wrap(text: str, width: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + ([cur] if cur else [])


def ragged_score(lines: list[str], width: int) -> int:
    return sum((width - len(l)) ** 2 for l in lines[:-1])


def main() -> None:
    width = int(sys.argv[1]) if len(sys.argv) > 1 else 28
    for name, fn in (("greedy", greedy_wrap), ("optimal", optimal_wrap)):
        lines = fn(SAMPLE, width)
        print(f"--- {name}: raggedness {ragged_score(lines, width)} ---")
        for l in lines:
            print(l.ljust(width) + "|")


if __name__ == "__main__":
    main()
