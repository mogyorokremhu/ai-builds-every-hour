"""Find palindromes: phrase check and longest palindromic substring."""


def is_palindrome(s: str) -> bool:
    t = [c.lower() for c in s if c.isalnum()]
    return t == t[::-1]


def longest_palindrome(s: str) -> str:
    best = ""
    for i in range(len(s)):
        for lo, hi in ((i, i), (i, i + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo -= 1
                hi += 1
            if hi - lo - 1 > len(best):
                best = s[lo + 1:hi]
    return best


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))
    print(longest_palindrome("forgeeksskeegfor"))
