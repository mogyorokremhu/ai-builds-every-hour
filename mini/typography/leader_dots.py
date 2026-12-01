"""Menu / table-of-contents style lines with dot leaders.

Usage: python leader_dots.py   (prints a demo)
"""


def leader(label: str, value: str, width: int = 40, fill: str = ".") -> str:
    """Return label and value separated by fill characters to exactly width."""
    gap = width - len(label) - len(value)
    if gap < 2:
        return f"{label} {value}"
    return f"{label} {fill * (gap - 2)} {value}"


if __name__ == "__main__":
    for name, price in [("Soup of the day", "4.50"), ("Grilled cheese", "7.25"),
                        ("Chocolate cake", "5.00"), ("Coffee", "2.10")]:
        print(leader(name, price))
    print()
    for ch, pg in [("Introduction", "1"), ("Methods", "14"), ("Results", "37")]:
        print(leader(ch, pg, 30, "·"))
