"""Longest common subsequence and longest common substring via dynamic programming."""


def lcs(a: str, b: str) -> str:
    """Longest common subsequence."""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            dp[i][j] = dp[i + 1][j + 1] + 1 if a[i] == b[j] else max(dp[i + 1][j], dp[i][j + 1])
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i]); i += 1; j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1
    return "".join(out)


def longest_common_substring(a: str, b: str) -> str:
    best, end = 0, 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best, end = cur[j], i
        prev = cur
    return a[end - best:end]


if __name__ == "__main__":
    print(lcs("AGGTAB", "GXTXAYB"))
    print(longest_common_substring("xabcdy", "zabcdw"))
    assert len(lcs("AGGTAB", "GXTXAYB")) == 4
    assert longest_common_substring("xabcdy", "zabcdw") == "abcd"
