"""Render a schedule timeline as an ASCII Gantt chart with a tick ruler.

Run: python gantt.py
"""


def gantt(timeline: list[str]) -> str:
    """timeline: one process name (or '.' for idle) per tick."""
    names = sorted({n for n in timeline if n != "."})
    rows = []
    for n in names:
        rows.append(f"{n:>4} |" + "".join("#" if t == n else " " for t in timeline))
    ruler = "".join(str(i % 10) for i in range(len(timeline)))
    rows.append("     +" + "-" * len(timeline))
    rows.append("      " + ruler)
    return "\n".join(rows)


if __name__ == "__main__":
    tl = list("AABBBAC.CC")
    out = gantt(tl)
    print(out)
    assert out.splitlines()[0] == "   A |##   #    "
    print("ok")
