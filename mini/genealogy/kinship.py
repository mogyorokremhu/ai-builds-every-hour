"""Compute what person b is to person a, from steps up to their common ancestor."""

ORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth"}


def relationship(a: int, b: int) -> str:
    """a, b = generations from the nearest common ancestor down to each person."""
    if a == 0 and b == 0:
        return "same person"
    if a == 0 or b == 0:
        n = max(a, b)
        base = "child" if n == 1 else "grandchild" if n == 2 else "great-" * (n - 2) + "grandchild"
        if b == 0:
            base = base.replace("child", "parent") if n == 1 else base.replace("grandchild", "grandparent")
        return base
    if a == 1 and b == 1:
        return "sibling"
    if min(a, b) == 1:
        n = max(a, b) - 1
        return ("great-" * (n - 1) + ("aunt/uncle" if a > b else "niece/nephew")).strip()
    cousin = min(a, b) - 1
    removed = abs(a - b)
    s = f"{ORD.get(cousin, str(cousin) + 'th')} cousin"
    if removed:
        s += f" {removed}x removed"
    return s


if __name__ == "__main__":
    for a, b in [(0, 1), (1, 1), (1, 2), (2, 1), (2, 2), (3, 2), (3, 3), (4, 2), (0, 3), (3, 0)]:
        print(f"({a},{b}) -> {relationship(a, b)}")
