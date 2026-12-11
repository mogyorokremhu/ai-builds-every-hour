"""Water-change maths: nitrate remaining after repeated partial changes."""


def after_changes(nitrate: float, fraction: float, changes: int) -> float:
    """Nitrate (ppm) left after `changes` water changes of `fraction` of the tank."""
    return nitrate * (1 - fraction) ** changes


def changes_needed(start: float, target: float, fraction: float) -> int:
    """Smallest number of changes that gets nitrate to `target` or below."""
    n = 0
    while start > target:
        start *= 1 - fraction
        n += 1
    return n


if __name__ == "__main__":
    print(f"80 ppm -> 20 ppm with 25% changes: {changes_needed(80, 20, 0.25)} changes")
    print(f"after 3 x 30%: {after_changes(80, 0.3, 3):.1f} ppm")
