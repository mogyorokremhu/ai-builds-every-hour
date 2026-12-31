"""UPC-A single-digit error finder: given a 12-digit code that fails its check, list single-digit fixes."""
import sys


def check_digit(d11: str) -> int:
    odd = sum(int(c) for c in d11[0::2])
    even = sum(int(c) for c in d11[1::2])
    return (10 - (odd * 3 + even) % 10) % 10


def valid(code: str) -> bool:
    return len(code) == 12 and code.isdigit() and check_digit(code[:11]) == int(code[11])


def single_digit_fixes(code: str) -> list[str]:
    out = []
    for i in range(12):
        for d in "0123456789":
            if d != code[i]:
                cand = code[:i] + d + code[i + 1:]
                if valid(cand):
                    out.append(cand)
    return out


if __name__ == "__main__":
    code = sys.argv[1] if len(sys.argv) > 1 else "036000291453"
    assert valid("036000291452") is True and valid("036000291453") is False
    bad = "036000291453"
    fixes = single_digit_fixes(bad)
    assert "036000291452" in fixes
    print(code, "valid" if valid(code) else f"invalid; {len(single_digit_fixes(code))} single-digit fixes")
