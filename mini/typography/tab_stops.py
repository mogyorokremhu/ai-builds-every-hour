"""Expand tabs to custom tab stops and show the stops on a ruler.

Usage: python tab_stops.py [stop,stop,...]
"""
import sys


def expand(line: str, stops: list[int]) -> str:
    """Replace each tab with spaces up to the next stop (default every 8)."""
    out = ""
    for ch in line:
        if ch == "\t":
            nxt = next((s for s in stops if s > len(out)), None)
            if nxt is None:
                nxt = (len(out) // 8 + 1) * 8
            out += " " * (nxt - len(out))
        else:
            out += ch
    return out


def ruler(stops: list[int], width: int = 40) -> str:
    return "".join("|" if i in stops else "." for i in range(width))


if __name__ == "__main__":
    stops = [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "10,20,30").split(",")]
    print(ruler(stops))
    for row in ["name\tqty\tprice", "apple\t3\t1.20", "watermelon\t1\t4.50"]:
        print(expand(row, stops))
