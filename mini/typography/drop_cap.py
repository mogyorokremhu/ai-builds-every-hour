"""Render a big ASCII drop cap beside a paragraph."""
import textwrap

CAPS = {
    "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  "],
    "A": [" ### ", "#   #", "#####", "#   #", "#   #"],
    "O": [" ### ", "#   #", "#   #", "#   #", " ### "],
    "I": ["#####", "  #  ", "  #  ", "  #  ", "#####"],
}


def drop_cap(text: str, width: int = 50) -> str:
    cap, rest = text[0].upper(), text[1:]
    art = CAPS.get(cap, [cap * 5] * 5)
    lines = textwrap.wrap(rest, width - 8)
    out = []
    for i in range(max(len(art), len(lines))):
        left = art[i] if i < len(art) else " " * 5
        right = lines[i] if i < len(lines) else ""
        out.append(f"{left}   {right}".rstrip())
    return "\n".join(out)


if __name__ == "__main__":
    print(drop_cap("Typography is the art of arranging type to make written language legible, readable and appealing when displayed."))
