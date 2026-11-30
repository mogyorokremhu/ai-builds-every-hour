"""Shell-style glob matching (*, ?, [abc], [a-z], [!x]) without backtracking blowup."""


def glob_match(pattern: str, text: str) -> bool:
    """Iterative two-pointer matcher with single-star backtracking (O(n*m) worst case)."""
    p = t = 0
    star = -1
    mark = 0
    while t < len(text):
        if p < len(pattern) and pattern[p] == "[":
            end = pattern.find("]", p + 2)
            if end != -1:
                if _in_class(pattern[p + 1:end], text[t]):
                    p, t = end + 1, t + 1
                    continue
                if star == -1:
                    return False
                p, mark = star + 1, mark + 1
                t = mark
                continue
        if p < len(pattern) and (pattern[p] == "?" or pattern[p] == text[t]) and pattern[p] != "*":
            p += 1
            t += 1
        elif p < len(pattern) and pattern[p] == "*":
            star, mark = p, t
            p += 1
        elif star != -1:
            p, mark = star + 1, mark + 1
            t = mark
        else:
            return False
    while p < len(pattern) and pattern[p] == "*":
        p += 1
    return p == len(pattern)


def _in_class(body: str, ch: str) -> bool:
    neg = body[:1] in ("!", "^")
    if neg:
        body = body[1:]
    i, hit = 0, False
    while i < len(body):
        if i + 2 < len(body) and body[i + 1] == "-":
            if body[i] <= ch <= body[i + 2]:
                hit = True
            i += 3
        else:
            if body[i] == ch:
                hit = True
            i += 1
    return hit != neg


if __name__ == "__main__":
    import fnmatch
    cases = [("*.py", "a.py"), ("*.py", "a.pyc"), ("a?c", "abc"), ("[a-c]x", "bx"), ("[!a-c]x", "bx"),
             ("*a*b*c", "xaybzc"), ("**", ""), ("a*", "a"), ("[abc", "[abc"), ("*x", "abc")]
    for p, t in cases:
        got = glob_match(p, t)
        if "[abc" not in p:
            assert got == fnmatch.fnmatchcase(t, p), (p, t, got)
        print(f"{p!r:10} {t!r:10} -> {got}")
    print("ok")
