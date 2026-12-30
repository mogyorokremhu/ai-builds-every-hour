"""Check a subtraction on the abacus by adding the answer back to the smaller number."""

def check_subtraction(a: int, b: int, answer: int) -> bool:
    """True when b + answer == a, the add-back check."""
    return b + answer == a

def add_back_log(a: int, b: int):
    """Compute a - b by rods, then log the add-back check digit by digit from the right."""
    ans = a - b
    x, y, carry, log = list(map(int, str(b)[::-1])), list(map(int, str(ans)[::-1])), 0, []
    for i in range(max(len(x), len(y))):
        s = (x[i] if i < len(x) else 0) + (y[i] if i < len(y) else 0) + carry
        log.append(f"rod {i}: {s % 10} carry {s // 10}")
        carry = s // 10
    if carry:
        log.append(f"rod {max(len(x), len(y))}: {carry}")
    return ans, log

if __name__ == "__main__":
    ans, log = add_back_log(9051, 3678)
    print(ans, *log, sep="\n")
    assert ans == 5373 and check_subtraction(9051, 3678, ans)
    assert not check_subtraction(9051, 3678, 5372)
    print("ok")
