"""Which volumes can be measured with two jugs? Reachable iff gcd divides target."""
from math import gcd


def can_measure(a: int, b: int, target: int) -> bool:
    """True if target litres can be measured with jugs a and b (target <= a + b)."""
    if target > a + b:
        return False
    return target % gcd(a, b) == 0


def reachable_bfs(a: int, b: int) -> set[int]:
    """Brute-force every total volume seen across states (x, y)."""
    seen, stack, vols = {(0, 0)}, [(0, 0)], set()
    while stack:
        x, y = stack.pop()
        vols.update((x, y, x + y))
        t = min(x, b - y)
        u = min(y, a - x)
        for s in ((a, y), (x, b), (0, y), (x, 0), (x - t, y + t), (x + u, y - u)):
            if s not in seen:
                seen.add(s)
                stack.append(s)
    return vols


if __name__ == "__main__":
    for a, b in ((3, 5), (4, 6), (7, 11)):
        bfs = reachable_bfs(a, b)
        for t in range(a + b + 1):
            assert (t in bfs) == can_measure(a, b, t), (a, b, t)
        print(f"jugs {a},{b}: measurable {sorted(bfs)}")
    print("formula matches brute force")
