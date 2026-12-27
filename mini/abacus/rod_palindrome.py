"""Reverse-and-add on rods: how many steps until a number becomes a palindrome?"""


def is_palindrome(n: int) -> bool:
    s = str(n)
    return s == s[::-1]


def reverse_add_steps(n: int, limit: int = 50) -> tuple[int, list[int]] | None:
    """Return (steps, trail) or None if no palindrome appears within `limit` steps."""
    trail = [n]
    for step in range(limit + 1):
        if is_palindrome(trail[-1]) and step > 0 or (step == 0 and is_palindrome(n)):
            return step, trail
        cur = trail[-1]
        trail.append(cur + int(str(cur)[::-1]))
    return None


if __name__ == "__main__":
    steps, trail = reverse_add_steps(87)
    print(" -> ".join(map(str, trail)))
    assert steps == 4 and trail[-1] == 4884
    assert reverse_add_steps(121) == (0, [121])
    assert reverse_add_steps(196, limit=20) is None
    print("steps", steps)
