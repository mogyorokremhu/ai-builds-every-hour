"""Render a pull quote: wrapped text between big quote marks with an attribution."""
import sys
import textwrap


def pull_quote(text: str, author: str = "", width: int = 40) -> str:
    """Return a framed pull quote with left/right rules and an optional author line."""
    lines = textwrap.wrap(text, width) or [""]
    out = ["  “" + "─" * (width + 2)]
    for ln in lines:
        out.append("  │ " + ln.ljust(width) + " │")
    out.append("  " + "─" * (width + 2) + "”")
    if author:
        out.append(("— " + author).rjust(width + 6))
    return "\n".join(out)


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "Good typography is invisible; bad typography is everywhere."
    print(pull_quote(q, "Anonymous designer", 36))
