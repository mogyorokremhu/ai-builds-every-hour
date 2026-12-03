"""Detect widows and orphans in a wrapped paragraph and report them.

A widow is a last line of one short word; an orphan here is a first line
that is a single word. Usage: python widows_orphans.py [width]
"""
import sys
import textwrap


def find_issues(text: str, width: int) -> list[str]:
    """Return human-readable issues for the paragraph wrapped at width."""
    lines = textwrap.wrap(text, width)
    issues = []
    if len(lines) > 1 and len(lines[-1].split()) == 1:
        issues.append(f"widow: last line is one word ({lines[-1]!r})")
    if len(lines) > 1 and len(lines[0].split()) == 1:
        issues.append(f"orphan: first line is one word ({lines[0]!r})")
    return issues


def best_width(text: str, lo: int = 20, hi: int = 60) -> int | None:
    """Smallest width in [lo, hi] with no widow/orphan, or None."""
    for w in range(lo, hi + 1):
        if not find_issues(text, w):
            return w
    return None


if __name__ == "__main__":
    t = "Typesetters have long fought against lonely words dangling at the end of paragraphs."
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    print("\n".join(textwrap.wrap(t, w)))
    print(find_issues(t, w) or "clean")
    print("best width:", best_width(t))
