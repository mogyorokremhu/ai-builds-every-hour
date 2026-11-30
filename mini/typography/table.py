"""Pretty box-drawing tables with per-column alignment, built from rows of data."""
import sys


def render(header, rows, align=None):
    """Return a Unicode box table. align: string of 'l', 'r', 'c' per column."""
    cols = len(header)
    align = (align or "l" * cols).ljust(cols, "l")
    data = [[str(c) for c in header]] + [[str(c) for c in r] for r in rows]
    widths = [max(len(r[i]) for r in data) for i in range(cols)]

    def fmt(cell, w, a):
        return cell.rjust(w) if a == "r" else cell.center(w) if a == "c" else cell.ljust(w)

    def line(l, m, r):
        return l + m.join("─" * (w + 2) for w in widths) + r

    out = [line("┌", "┬", "┐")]
    out.append("│" + "│".join(" " + fmt(data[0][i], widths[i], "c") + " " for i in range(cols)) + "│")
    out.append(line("├", "┼", "┤"))
    for r in data[1:]:
        out.append("│" + "│".join(" " + fmt(r[i], widths[i], align[i]) + " " for i in range(cols)) + "│")
    out.append(line("└", "┴", "┘"))
    return "\n".join(out)


if __name__ == "__main__":
    print(render(["Planet", "Moons", "Day (h)"],
                 [["Mercury", 0, 1407.6], ["Earth", 1, 24.0], ["Jupiter", 95, 9.9]], "lrr"))
