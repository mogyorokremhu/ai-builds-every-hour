"""Align numbers on their decimal point in a column."""
import sys


def align(values: list[str]) -> list[str]:
    """Pad so every decimal point (or end of an integer) lines up."""
    left = max(len(v.split(".")[0]) for v in values)
    right = max((len(v.split(".")[1]) if "." in v else -1) for v in values)
    out = []
    for v in values:
        ip, _, fp = v.partition(".")
        s = ip.rjust(left)
        if right >= 0:
            s += ("." + fp).ljust(right + 1) if "." in v else " " * (right + 1)
        out.append(s)
    return out


if __name__ == "__main__":
    vals = sys.argv[1:] or ["3.14159", "42", "-0.5", "1200.75", "7"]
    for line in align(vals):
        print("|" + line + "|")
